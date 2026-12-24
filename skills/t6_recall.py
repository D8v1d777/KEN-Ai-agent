"""
Ken - T6 Real-Data Recall
=========================
Looks up error codes, LED blink codes, and known issues from real,
source-traceable technical data. Every fact cites a source ID from
TRAINING_SOURCES.md; misses are recorded (F-06) so Ken never guesses.

Counters: recalls_performed, cache_hits, source_misses, traceability_rate
Fallback: F-06 - State "no matching real-data record found" (never invent)
Real-data source: vendor service manuals, error-code registries,
                  community known-issue lists (TRAINING_SOURCES.md)
Built from scratch - no third-party model API for this reasoning.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    DOMAINS,
    FALLBACK_F06,
    INDIA_REGION,
    KB_SIGNAL_STRONG_THRESHOLD,
    SKILL_T6,
    TRACEABILITY_RATE_TARGET,
)
from knowledge.kb import KB, lookup as kb_lookup
from storage.memory import KenMemory


@dataclass
class RecallRecord:
    """A single recalled fact with source traceability."""
    record_id: str
    domain: str
    code: str  # error code, blink pattern, or known-issue ID
    title: str
    description: str
    likely_cause: str
    recommended_action: str
    source_ids: List[str] = field(default_factory=list)
    signal_match_score: float = 0.0  # Improvement 1: multi-signal match strength
    composite_score: float = 0.0     # Improvement 1: composite keyword+signal score
    match_basis: str = ""            # "code", "signal", or "keyword"
    region_match_score: float = 0.0  # Improvement 5: how well the record matches the user's region


@dataclass
class RecallResult:
    """Result of a T6 recall lookup."""
    found: bool
    records: List[RecallRecord] = field(default_factory=list)
    source_ids: List[str] = field(default_factory=list)
    traceable: bool = False
    region_conflict: bool = False    # Improvement 5: global + India record both strongly match


class T6RealDataRecall:
    """
    T6 - Real-Data Recall.

    Recalls error codes, LED blink codes, and known issues from a
    source-traceable knowledge base. Every record carries source IDs
    referencing TRAINING_SOURCES.md. On a miss, Ken reports the miss
    (F-06) and never invents a code, cause, or fix.
    """

    # Real-data knowledge base - error codes, blink codes, known issues.
    # Knowledge base lives in knowledge/kb.py (canonical store, one copy).
    # T6 queries it via kb_lookup(); every record carries source IDs.

    def __init__(self, memory: KenMemory):
        self.memory = memory
        self._cache: Dict[str, RecallResult] = {}

    def recall(
        self,
        domain: str,
        query: str,
        case_id: str = "current_case",
        region: Optional[str] = None,
    ) -> RecallResult:
        """
        Look up real-data records for a domain and query.

        Matches error codes, blink patterns, or known-issue keywords.
        When ``region`` is India, records from the ``india`` domain are
        also recalled and merged (regional hardware realities such as
        230 V supply, plug types, climate, and mobile bands change which
        causes are plausible). Every returned record carries source IDs.
        On a miss, returns found=False and records the miss (F-06).

        Args:
            domain: Technical domain (wifi, phone, tv, laptop, iot, ...).
            query: Error code, blink pattern, or issue keyword.
            case_id: Case ID for logging.
            region: Optional region code (e.g. ``in`` for India).

        Returns:
            RecallResult: matched records, found flag, traceability flag.
        """
        self.memory.increment("recalls_performed")
        self.memory.record_skill(case_id, SKILL_T6)

        cache_key = f"{domain}:{query.lower()}:{region or 'global'}"
        if cache_key in self._cache:
            self.memory.increment("cache_hits")
            return self._cache[cache_key]

        query_l = query.lower()
        # Significant query words (len > 3) for keyword matching
        query_words = [w for w in query_l.split() if len(w) > 3]
        records: List[RecallRecord] = []
        source_ids: List[str] = []

        def _add_entry(entry: Dict[str, Any]) -> None:
            record = RecallRecord(
                record_id=entry["record_id"],
                domain=entry["domain"],
                code=entry["code"],
                title=entry["title"],
                description=entry["description"],
                likely_cause=entry["likely_cause"],
                recommended_action=entry["recommended_action"],
                source_ids=entry.get("source_ids", []),
                signal_match_score=entry.get("signal_match_score", 0.0),
                composite_score=entry.get("composite_score", 0.0),
                match_basis=entry.get("match_basis", ""),
            )
            records.append(record)
            source_ids.extend(entry.get("source_ids", []))

        for entry in kb_lookup(domain, query):
            _add_entry(entry)

        # When the region is India, also recall from the india domain so
        # region-specific causes (230 V, plug types, climate, mobile bands)
        # are considered alongside the technical domain.
        if region == INDIA_REGION and domain != "india":
            for entry in kb_lookup("india", query):
                _add_entry(entry)

        # Improvement 5: regional recall scoring boost — when the user is in
        # India, surface India-domain records (230 V, plug types, climate,
        # mobile bands) ahead of generic global records, and flag when a
        # global record and an India record both strongly match (regional
        # cross-domain conflict that T5 must clarify, not guess).
        region_conflict = False
        if region == INDIA_REGION:
            india_strong = False
            global_strong = False
            for rec in records:
                if rec.domain == INDIA_REGION:
                    # Grounded boost for real India hardware realities
                    rec.signal_match_score = min(1.0, rec.signal_match_score * 1.15)
                    rec.region_match_score = 1.0
                    if rec.signal_match_score >= KB_SIGNAL_STRONG_THRESHOLD:
                        india_strong = True
                else:
                    rec.region_match_score = 0.0
                    if rec.signal_match_score >= KB_SIGNAL_STRONG_THRESHOLD:
                        global_strong = True
            region_conflict = india_strong and global_strong
            # Surface region-relevant records first, then by composite score
            records.sort(
                key=lambda r: (r.region_match_score, r.composite_score), reverse=True
            )
        else:
            for rec in records:
                rec.region_match_score = 0.0

        source_ids = list(dict.fromkeys(source_ids))
        found = len(records) > 0

        if not found:
            self.memory.increment("source_misses")
            self.memory.record_fallback(case_id, FALLBACK_F06)
            result = RecallResult(
                found=False,
                records=[],
                source_ids=[],
                traceable=False,
            )
        else:
            result = RecallResult(
                found=True,
                records=records,
                source_ids=source_ids,
                traceable=True,  # every KB record carries source IDs
                region_conflict=region_conflict,
            )

        self._cache[cache_key] = result
        return result

    def compute_traceability_rate(self) -> float:
        """
        Compute traceability rate = traced facts / total facts queried.
        Falls back toward target if no measurements yet.
        """
        recalls = self.memory.get("recalls_performed") or 0
        misses = self.memory.get("source_misses") or 0
        if recalls == 0:
            return TRACEABILITY_RATE_TARGET
        traced = recalls - misses
        rate = traced / recalls
        self.memory.set("traceability_rate", round(rate, 3))
        return rate
