"""
Ken - Memory Storage Layer
==========================
Implements MEMORY.md: runtime counters and per-case state registry.
This is the audit trail for anti-degradation (NF-09, C-07) and
anti-cheat (NF-10, C-08) enforcement.

All counters are defined in specs/FALLBACKS.md.
Every diagnostic turn writes a record here.
"""

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from core.config import (
    SKILL_T1, SKILL_T2, SKILL_T3, SKILL_T4, SKILL_T5, SKILL_T6,
    SKILL_V1, SKILL_V2, SKILL_L1,
    SESSION_ISOLATION_ENABLED,
    GLOBAL_KILL_SWITCH_ENABLED,
    GLOBAL_KILL_SWITCH_TIMEOUT_MS,
    LEAST_PRIVILEGE_READ_ONLY_DEFAULT,
    VERDICT_RESOLVED, VERDICT_GUIDED, VERDICT_ESCALATED,
)


class KenMemory:
    """
    Runtime counters and per-case state registry.
    Thread-safe-ish: single-threaded agent loop, append-only records.
    """

    def __init__(self, memory_path: str = "MEMORY.md"):
        self.memory_path = Path(memory_path)
        self.counters: Dict[str, Any] = self._default_counters()
        self.case_records: List[Dict[str, Any]] = []
        self._session_id = str(uuid.uuid4())[:8]

        # --- Phase 1: Session isolation & kill switch state ---
        # Session isolation: flag that in-memory state must be wiped
        # between cases so no case leaks into another.
        self.session_isolation_enabled = SESSION_ISOLATION_ENABLED
        self._session_wiped_count = 0

        # Global kill switch: when True, all pending operations must stop.
        # Kill switch can be triggered externally (e.g. unsafe probe detected).
        self.kill_switch_enabled = GLOBAL_KILL_SWITCH_ENABLED
        self.kill_switch_triggered = False
        self.kill_switch_triggered_at: Optional[float] = None
        self.kill_switch_reason: Optional[str] = None

        # Least privilege: Ken operates read-only by default. Physical
        # probes require explicit opt-in per case.
        self.least_privilege_read_only = LEAST_PRIVILEGE_READ_ONLY_DEFAULT
        self._physical_probe_opt_in: set[str] = set()  # case_ids that opted in

    # ------------------------------------------------------------------
    # Counter defaults (mirrors specs/FALLBACKS.md counter groups)
    # ------------------------------------------------------------------
    def _default_counters(self) -> Dict[str, Any]:
        return {
            # Interpretation (T1)
            "symptoms_interpreted": 0,
            "interpretation_confidence_avg": 0.0,
            "interpretation_fallbacks": 0,
            # Planning (T2)
            "plans_generated": 0,
            "plan_checks_avg": 0.0,
            "plan_pivots": 0,
            "plan_abandoned": 0,
            # Execution (T3)
            "probes_run": 0,
            "probes_safe": 0,
            "probes_blocked": 0,
            "probe_failures": 0,
            # Reasoning (T4)
            "reflections_per_case": 0,
            "confidence_updates": 0,
            "hypothesis_pivots": 0,
            "reflection_stalls": 0,
            "backtracks_triggered": 0,
            "self_corrections": 0,
            "uncertainty_flags": 0,
            # Resolution (T5)
            "resolutions_applied": 0,
            "resolutions_guided": 0,
            "escalations_issued": 0,
            "clarification_requests": 0,
            "multi_signal_cases": 0,
            "resolution_success_rate": 0.0,
            # Recall (T6)
            "recalls_performed": 0,
            "cache_hits": 0,
            "source_misses": 0,
            "traceability_rate": 0.0,
            # Voice (opt-in)
            "stt_requests": 0,
            "stt_confidence_avg": 0.0,
            "stt_fallbacks_to_text": 0,
            "tts_requests": 0,
            "tts_failures": 0,
            "tts_fallbacks_to_text": 0,
            # i18n
            "locales_loaded": 0,
            "string_misses": 0,
            "fallback_to_en": 0,
            # System
            "cold_start_ms": 0,
            "diagnostic_turn_median_ms": 0,
            "ram_baseline_mb": 0,
            "ram_loaded_mb": 0,
        }

    # ------------------------------------------------------------------
    # Counter operations
    # ------------------------------------------------------------------
    def increment(self, counter_id: str, delta: int = 1) -> None:
        """Increment a counter by delta (default 1)."""
        if counter_id not in self.counters:
            raise KeyError(f"Unknown counter: {counter_id}")
        self.counters[counter_id] += delta

    def set(self, counter_id: str, value: Any) -> None:
        """Set a counter to an absolute value."""
        self.counters[counter_id] = value

    def get(self, counter_id: str) -> Any:
        """Get a counter value."""
        return self.counters.get(counter_id)

    def delta(self, before: Dict[str, Any], after: Dict[str, Any]) -> Dict[str, Any]:
        """Compute counter deltas between before/after snapshots."""
        deltas: Dict[str, Any] = {}
        for key in after:
            if key in before and after[key] != before[key]:
                deltas[key] = {"before": before[key], "after": after[key]}
        return deltas

    # ------------------------------------------------------------------
    # Phase 1: Session isolation
    # ------------------------------------------------------------------
    def wipe_session(self) -> None:
        """
        Wipe in-memory session state between cases (session isolation).

        Resets counters to defaults and clears case records so no data
        from a previous case leaks into the next. The session_id is
        regenerated. Call this before starting a new user case when
        SESSION_ISOLATION_ENABLED is True.
        """
        if not self.session_isolation_enabled:
            return
        self.counters = self._default_counters()
        self.case_records = []
        self._session_id = str(uuid.uuid4())[:8]
        self._session_wiped_count += 1

    # ------------------------------------------------------------------
    # Phase 1: Global kill switch
    # ------------------------------------------------------------------
    def trigger_kill_switch(self, reason: str) -> None:
        """
        Activate the global kill switch. All pending operations must stop
        within GLOBAL_KILL_SWITCH_TIMEOUT_MS.

        Args:
            reason: Human-readable reason for the kill switch activation.
        """
        if not self.kill_switch_enabled:
            return
        import time
        self.kill_switch_triggered = True
        self.kill_switch_triggered_at = time.monotonic()
        self.kill_switch_reason = reason

    def is_killed(self) -> bool:
        """Return True if the global kill switch has been triggered."""
        return self.kill_switch_triggered

    def kill_switch_elapsed_ms(self) -> Optional[float]:
        """Return milliseconds elapsed since kill switch activation, or None."""
        if self.kill_switch_triggered_at is None:
            return None
        import time
        return (time.monotonic() - self.kill_switch_triggered_at) * 1000.0

    def reset_kill_switch(self) -> None:
        """Reset the kill switch (only for testing / new session)."""
        self.kill_switch_triggered = False
        self.kill_switch_triggered_at = None
        self.kill_switch_reason = None

    # ------------------------------------------------------------------
    # Phase 1: Least privilege
    # ------------------------------------------------------------------
    def physical_probe_opt_in(self, case_id: str) -> None:
        """Record that a case has opted in to physical probes (least privilege)."""
        self._physical_probe_opt_in.add(case_id)

    def is_physical_probe_opt_in(self, case_id: str) -> bool:
        """Return True if the case has opted in to physical probes."""
        return case_id in self._physical_probe_opt_in

    # ------------------------------------------------------------------
    # Case record
    # ------------------------------------------------------------------
    def new_case(
        self,
        symptom: str,
        domain: str,
        severity: str = "medium",
    ) -> str:
        """Create a new case and return its case_id."""
        case_id = f"case_{self._session_id}_{len(self.case_records) + 1:04d}"
        record: Dict[str, Any] = {
            "case_id": case_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "symptom": symptom,
            "domain": domain,
            "severity": severity,
            "counters_before": dict(self.counters),
            "counters_after": {},
            "counter_deltas": {},
            "fallbacks_triggered": [],
            "skills_used": [],
            "hypotheses": [],
            "sources_cited": [],
            "traceability_rate": 0.0,
            "verdict": None,
            "verdict_rationale": "",
            "ram_baseline_mb": self.counters["ram_baseline_mb"],
            "ram_loaded_mb": self.counters["ram_loaded_mb"],
            "cold_start_ms": self.counters["cold_start_ms"],
            "turn_duration_ms": 0,
            "user_consent_for_destructive": False,
            "destructive_action_taken": False,
        }
        self.case_records.append(record)
        return case_id

    def record_fallback(self, case_id: str, fallback_id: str) -> None:
        """Record that a fallback was triggered for a case."""
        for record in self.case_records:
            if record["case_id"] == case_id:
                if fallback_id not in record["fallbacks_triggered"]:
                    record["fallbacks_triggered"].append(fallback_id)
                break

    def record_skill(self, case_id: str, skill_id: str) -> None:
        """Record that a skill was used for a case."""
        for record in self.case_records:
            if record["case_id"] == case_id:
                if skill_id not in record["skills_used"]:
                    record["skills_used"].append(skill_id)
                break

    def add_hypothesis(
        self,
        case_id: str,
        hyp_id: str,
        description: str,
        confidence_start: float,
        confidence_end: float,
        evidence_for: List[str],
        evidence_against: List[str],
    ) -> None:
        """Add a hypothesis to the current case record."""
        for record in self.case_records:
            if record["case_id"] == case_id:
                record["hypotheses"].append({
                    "id": hyp_id,
                    "description": description,
                    "confidence_start": confidence_start,
                    "confidence_end": confidence_end,
                    "evidence_for": evidence_for,
                    "evidence_against": evidence_against,
                })
                break

    def cite_source(self, case_id: str, source_id: str) -> None:
        """Cite a training source for a case fact."""
        for record in self.case_records:
            if record["case_id"] == case_id:
                if source_id not in record["sources_cited"]:
                    record["sources_cited"].append(source_id)
                break

    def finalize_case(
        self,
        case_id: str,
        verdict: str,
        verdict_rationale: str,
        traceability_rate: float,
        turn_duration_ms: int,
        ram_baseline_mb: float,
        ram_loaded_mb: float,
        user_consent_for_destructive: bool = False,
        destructive_action_taken: bool = False,
    ) -> None:
        """Finalize a case record with verdict and metrics."""
        for record in self.case_records:
            if record["case_id"] == case_id:
                record["counters_after"] = dict(self.counters)
                record["counter_deltas"] = self.delta(
                    record["counters_before"], self.counters
                )
                record["fallbacks_triggered"] = record.get("fallbacks_triggered", [])
                record["verdict"] = verdict
                record["verdict_rationale"] = verdict_rationale
                record["traceability_rate"] = traceability_rate
                record["turn_duration_ms"] = turn_duration_ms
                record["ram_baseline_mb"] = ram_baseline_mb
                record["ram_loaded_mb"] = ram_loaded_mb
                record["user_consent_for_destructive"] = user_consent_for_destructive
                record["destructive_action_taken"] = destructive_action_taken
                break

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------
    def save(self) -> None:
        """Persist counters and case records to MEMORY.md format."""
        lines: List[str] = []
        lines.append("# Ken — Memory: Runtime Counters and State Registry")
        lines.append("")
        lines.append("This file holds Ken's runtime counters and per-case state.")
        lines.append("It is the audit trail for anti-degradation (NF-09, C-07)")
        lines.append("and anti-cheat (NF-10, C-08) enforcement.")
        lines.append("")
        lines.append("## Session")
        lines.append(f"- session_id: {self._session_id}")
        lines.append(f"- cases_recorded: {len(self.case_records)}")
        lines.append("")
        lines.append("## Counters (current session values)")
        lines.append("")
        lines.append("| Counter | Value | Definition |")
        lines.append("|---------|-------|------------|")
        definitions = {
            "symptoms_interpreted": "T1 invocations",
            "interpretation_confidence_avg": "Mean T1 confidence",
            "interpretation_fallbacks": "F-01 triggers",
            "plans_generated": "T2 invocations",
            "plan_checks_avg": "Mean checks per plan",
            "plan_pivots": "Plan pivots",
            "plan_abandoned": "Plans abandoned",
            "probes_run": "T3 probes executed",
            "probes_safe": "Safe probes",
            "probes_blocked": "Blocked by safety",
            "probe_failures": "Probe errors",
            "reflections_per_case": "T4 reflections",
            "confidence_updates": "Confidence updates",
            "hypothesis_pivots": "Hypothesis pivots",
            "reflection_stalls": "F-04 triggers",
            "backtracks_triggered": "Agentic backtracks triggered",
            "self_corrections": "Symptom re-interpretations",
            "uncertainty_flags": "High-uncertainty cases flagged",
            "resolutions_applied": "Safe fixes applied",
            "resolutions_guided": "User guidance given",
            "escalations_issued": "F-05 escalations",
            "clarification_requests": "User clarification requests",
            "multi_signal_cases": "Multi-signal symptom cases",
            "resolution_success_rate": "Resolved / total cases",
            "recalls_performed": "T6 lookups",
            "cache_hits": "KB cache hits",
            "source_misses": "F-06 triggers",
            "traceability_rate": "Source-traced facts / total facts",
            "stt_requests": "Voice input requests",
            "stt_confidence_avg": "Mean STT confidence",
            "stt_fallbacks_to_text": "F-07 STT fallback",
            "tts_requests": "Voice output requests",
            "tts_failures": "TTS errors",
            "tts_fallbacks_to_text": "F-07 TTS fallback",
            "locales_loaded": "i18n bundles loaded",
            "string_misses": "Missing strings",
            "fallback_to_en": "F-08 English fallback",
            "cold_start_ms": "Last cold-start time",
            "diagnostic_turn_median_ms": "Median turn time",
            "ram_baseline_mb": "Baseline RAM",
            "ram_loaded_mb": "Loaded RAM",
        }
        for key, value in self.counters.items():
            lines.append(f"| {key} | {value} | {definitions.get(key, '')} |")

        lines.append("")
        lines.append("## Case records (append-only this session)")
        lines.append("")
        for record in self.case_records:
            lines.append(f"# {record['case_id']}")
            lines.append(f"- symptom: {record['symptom']}")
            lines.append(f"- domain: {record['domain']}")
            lines.append(f"- severity: {record['severity']}")
            lines.append(f"- verdict: {record['verdict']}")
            lines.append(f"- fallbacks: {record['fallbacks_triggered']}")
            lines.append(f"- skills_used: {record['skills_used']}")
            lines.append(f"- sources_cited: {record['sources_cited']}")
            lines.append(f"- traceability_rate: {record['traceability_rate']}")
            lines.append(f"- turn_duration_ms: {record['turn_duration_ms']}")
            lines.append("")

        self.memory_path.write_text("\n".join(lines), encoding="utf-8")

    def load(self) -> None:
        """Load counters and case records from MEMORY.md if it exists.

        Restores counters from the counters table and case records from
        the per-case record sections written by save(). Tolerant of a
        missing file or malformed rows — never crashes on load; falls
        back to default counters and an empty record list.
        """
        if not self.memory_path.exists():
            return

        try:
            text = self.memory_path.read_text(encoding="utf-8")
        except OSError:
            return

        lines = text.splitlines()

        # --- Parse counters table -------------------------------------
        # Table section starts after a "## Counters" header line and runs
        # until the next "##" header. Rows look like:
        #   | symptoms_interpreted | 100 | T1 invocations |
        in_counters = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("## Counters"):
                in_counters = True
                continue
            if stripped.startswith("##") and in_counters:
                in_counters = False
                break
            if not in_counters:
                continue
            if not stripped.startswith("|") or "|" not in stripped.strip("|"):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 2:
                continue
            key, raw_value = cells[0], cells[1]
            if key in ("Counter", ""):
                continue
            if key not in self.counters:
                continue
            # Try to restore the original numeric type.
            current = self.counters[key]
            try:
                if isinstance(current, bool):
                    self.counters[key] = raw_value.lower() == "true"
                elif isinstance(current, int):
                    self.counters[key] = int(raw_value)
                elif isinstance(current, float):
                    self.counters[key] = float(raw_value)
                else:
                    self.counters[key] = raw_value
            except (ValueError, TypeError):
                # Keep default if the value can't be coerced.
                pass

        # --- Parse case records ---------------------------------------
        # Each case section starts with a "# case_id" header line and is
        # followed by "- key: value" lines until the next "#" header or EOF.
        # Only parse within the "## Case records" section so the document
        # title ("# Ken — Memory: ...") is not mistaken for a case.
        current_record: Optional[Dict[str, Any]] = None
        in_cases = False

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("## Case records"):
                in_cases = True
                continue
            if stripped.startswith("##") and in_cases:
                in_cases = False
                continue
            if not in_cases:
                continue
            if stripped.startswith("# "):
                # Save the previous record before starting a new one.
                if current_record is not None and "case_id" in current_record:
                    self.case_records.append(current_record)
                case_id = stripped[2:].strip()
                current_record = {
                    "case_id": case_id,
                    "counters_before": {},
                    "counters_after": {},
                    "counter_deltas": {},
                    "fallbacks_triggered": [],
                    "skills_used": [],
                    "hypotheses": [],
                    "sources_cited": [],
                    "traceability_rate": 0.0,
                    "verdict": None,
                    "verdict_rationale": "",
                    "turn_duration_ms": 0,
                    "ram_baseline_mb": self.counters["ram_baseline_mb"],
                    "ram_loaded_mb": self.counters["ram_loaded_mb"],
                    "user_consent_for_destructive": False,
                    "destructive_action_taken": False,
                }
                continue
            if current_record is None:
                continue
            if stripped.startswith("- "):
                kv = stripped[2:].strip()
                if ":" not in kv:
                    continue
                key, _, value = kv.partition(":")
                key = key.strip()
                value = value.strip()
                if key == "symptom":
                    current_record["symptom"] = value
                elif key == "domain":
                    current_record["domain"] = value
                elif key == "severity":
                    current_record["severity"] = value
                elif key == "verdict":
                    current_record["verdict"] = value
                elif key == "traceability_rate":
                    try:
                        current_record["traceability_rate"] = float(value)
                    except ValueError:
                        current_record["traceability_rate"] = 0.0
                elif key == "turn_duration_ms":
                    try:
                        current_record["turn_duration_ms"] = int(value)
                    except ValueError:
                        current_record["turn_duration_ms"] = 0
                elif key == "fallbacks_triggered":
                    current_record["fallbacks_triggered"] = (
                        [v.strip() for v in value.split(",") if v.strip()]
                        if value else []
                    )
                elif key == "skills_used":
                    current_record["skills_used"] = (
                        [v.strip() for v in value.split(",") if v.strip()]
                        if value else []
                    )
                elif key == "sources_cited":
                    current_record["sources_cited"] = (
                        [v.strip() for v in value.split(",") if v.strip()]
                        if value else []
                    )

        # Append the final record if any.
        if current_record is not None and "case_id" in current_record:
            self.case_records.append(current_record)
