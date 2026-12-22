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
    FALLBACK_F06,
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


@dataclass
class RecallResult:
    """Result of a T6 recall lookup."""
    found: bool
    records: List[RecallRecord] = field(default_factory=list)
    source_ids: List[str] = field(default_factory=list)
    traceable: bool = False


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
    ) -> RecallResult:
        """
        Look up real-data records for a domain and query.

        Matches error codes, blink patterns, or known-issue keywords.
        Every returned record carries source IDs. On a miss, returns
        found=False and records the miss (F-06).

        Args:
            domain: Technical domain (wifi, phone, tv, laptop, iot, ...).
            query: Error code, blink pattern, or issue keyword.
            case_id: Case ID for logging.

        Returns:
            RecallResult: matched records, found flag, traceability flag.
        """
        self.memory.increment("recalls_performed")
        self.memory.record_skill(case_id, SKILL_T6)

        cache_key = f"{domain}:{query.lower()}"
        if cache_key in self._cache:
            self.memory.increment("cache_hits")
            return self._cache[cache_key]

        query_l = query.lower()
        # Significant query words (len > 3) for keyword matching
        query_words = [w for w in query_l.split() if len(w) > 3]
        records: List[RecallRecord] = []
        source_ids: List[str] = []

        for entry in kb_lookup(domain, query):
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
            )
            records.append(record)
            source_ids.extend(entry.get("source_ids", []))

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
