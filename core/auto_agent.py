"""
Ken - Auto Agent: Autonomous Technical Troubleshooting
======================================================

KenAutoAgent runs Ken's observe -> plan -> act -> reflect -> resolve loop
*without a manual Python interface*. It is the replacement for the
manual input() loop in interface/cli_ui.py:

- Auto-diagnoses any complaint passed to it programmatically
  (no `input("You: ")` prompts).
- Auto-probes the local device for common issues (Wi-Fi, network adapter,
  storage, battery/charger, gateway ping) and auto-diagnoses any anomaly
  it finds — Ken runs himself instead of waiting for a user to type.
- Auto-resolves what it can safely fix using real, source-traceable KB
  records only (never guesses, never fabricates confidence — C-08).
- Auto-escalates what it cannot safely resolve, or routes to a human when
  confidence is below the 70% human-route threshold.
- Only interrupts the user when clarification is genuinely needed or when
  human routing is required.

Every Phase 1 safety guardrail from core/config.py stays fully enforced:
session isolation, global kill switch, least-privilege read-only default,
pre-execution probe validation, physical-probe opt-in, human confirmation
for destructive actions, and output validation.

Built from scratch — no third-party model API in the reasoning path (C-01).
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.agent import KenAgent
from core.config import (
    CONFIDENCE_HUMAN_ROUTE_THRESHOLD,
    CONFIDENCE_THRESHOLD_ESCALATE,
    CONFIDENCE_THRESHOLD_RESOLVE,
    DEFAULT_REGION,
    INDIA_REGION,
)
from skills.t3_execution import T3LocalExecution
from storage.memory import KenMemory


# Safe probes used by the auto-scan. These are read-only / local-state
# probes that do not require the physical-probe opt-in (see
# PHYSICAL_PROBE_REQUIRES_OPT_IN in core/config.py) and never touch a
# device destructively.
AUTO_SCAN_PROBES: List[str] = [
    "ping",
    "wifi_status",
    "adapter_status",
    "storage_usage",
    "battery_charger_state",
]

# Output keywords that indicate a probe found a real problem on the local
# device. When a probe succeeds but its output mentions one of these, the
# auto agent treats it as an anomaly worth diagnosing.
ANOMALY_KEYWORDS: Dict[str, List[str]] = {
    "wifi_status": ["not connected", "disconnected", "no internet", "limited", "weak"],
    "adapter_status": ["disabled", "down", "no link", "not connected", "error"],
    "storage_usage": ["full", "critically low", "no space", "90%", "95%", "99%"],
    "battery_charger_state": [
        "low battery",
        "critical",
        "not charging",
        "plugged in, not charging",
        "battery failing",
    ],
    "ping": ["unreachable", "timeout", "100% packet loss", "no response"],
}


@dataclass
class AutoDiagnosis:
    """Result of one auto-diagnosis turn."""

    case_id: str
    complaint: str
    verdict: str  # resolved | guided | escalated | clarification_needed | blocked
    rationale: str
    domain: str
    severity: str
    confidence: float
    needs_user_input: bool  # True when clarification or human routing required
    auto_action: str  # resolved | guided | escalated | awaiting_user | blocked | scanned
    fixes: List[str] = field(default_factory=list)
    guidance: List[str] = field(default_factory=list)
    escalation_summary: Optional[str] = None
    clarification_questions: List[str] = field(default_factory=list)
    fixes_applied: List[str] = field(default_factory=list)
    guidance_steps: List[str] = field(default_factory=list)
    probe_results: List[Dict[str, Any]] = field(default_factory=list)
    recall: Dict[str, Any] = field(default_factory=dict)
    sources_cited: List[str] = field(default_factory=list)
    traceability_rate: float = 0.0
    turn_duration_ms: int = 0
    uncertainty: Dict[str, Any] = field(default_factory=dict)
    lingual: Dict[str, Any] = field(default_factory=dict)
    backtracks: int = 0
    self_corrections: int = 0
    kill_switch_active: bool = False


class KenAutoAgent:
    """
    Autonomous wrapper around KenAgent.

    KenAgent.diagnose() does the real diagnostic work; KenAutoAgent adds
    the automation layer: programmatic complaint intake, local-device
    auto-probing, verdict-driven auto action (resolve/guide/escalate), and
    human-readable auto reporting — with zero manual input() prompts.
    """

    def __init__(
        self,
        memory: Optional[KenMemory] = None,
        agent: Optional[KenAgent] = None,
        auto_resolve: bool = True,
        scan_interval_seconds: int = 300,
        region: str = DEFAULT_REGION,
    ) -> None:
        self.memory = memory or KenMemory()
        self.agent = agent or KenAgent(self.memory)
        self.t3 = T3LocalExecution(self.memory)
        self.auto_resolve = auto_resolve
        self.scan_interval_seconds = max(60, scan_interval_seconds)
        self.region = region
        self._running = False
        self.cases_auto_diagnosed = 0
        self.anomalies_detected = 0

    # ------------------------------------------------------------------
    # Public entry points
    # ------------------------------------------------------------------

    def diagnose_complaint(
        self,
        complaint: str,
        case_id: Optional[str] = None,
        user_consent_for_destructive: bool = False,
        region: Optional[str] = None,
    ) -> AutoDiagnosis:
        """
        Auto-diagnose one user complaint end to end.

        Runs KenAgent.diagnose() and maps its verdict to an auto action:

        - resolved      -> auto_action "resolved"   (safe fix applied)
        - guided        -> auto_action "guided"     (user guidance given)
        - escalated     -> auto_action "escalated"  (human/technician needed)
        - clarification_needed -> auto_action "awaiting_user" (needs input)

        No manual input() is used. If clarification is needed, the questions
        are returned in clarification_questions and needs_user_input is True
        so the caller (auto interface) can ask the user once and call again
        with user_answers if desired.
        """
        start_ms = time.monotonic()
        if case_id is None:
            case_id = f"auto_case_{int(start_ms * 1000)}"
        region = region or self.region

        # Global kill switch short-circuit (Phase 1 safety).
        if self.memory.is_killed():
            return AutoDiagnosis(
                case_id=case_id,
                complaint=complaint,
                verdict="escalated",
                rationale=(
                    f"Global kill switch active ({self.memory.kill_switch_reason}). "
                    "Auto-diagnosis halted for safety."
                ),
                domain="unknown",
                severity="high",
                confidence=0.0,
                needs_user_input=False,
                auto_action="blocked",
                escalation_summary="Kill switch active — case halted for safety.",
                kill_switch_active=True,
                turn_duration_ms=int((time.monotonic() - start_ms) * 1000),
            )

        result = self.agent.diagnose(
            raw_complaint=complaint,
            case_id=case_id,
            user_consent_for_destructive=user_consent_for_destructive,
        )

        verdict = result.get("verdict", "escalated")
        top_conf = result.get("uncertainty", {}).get("top_confidence", 0.0)
        uncertainty_flagged = result.get("uncertainty", {}).get("flagged", False)
        needs_clarification = result.get("needs_clarification", False)

        # Auto action mapping (no guessing: a low-confidence resolved/guided
        # verdict is re-routed to escalation by KenAgent itself below the
        # 70% human-route threshold).
        if verdict == "resolved":
            auto_action = "resolved"
            needs_user_input = False
        elif verdict == "guided":
            auto_action = "guided"
            needs_user_input = False
        elif verdict == "clarification_needed":
            auto_action = "awaiting_user"
            needs_user_input = True
        else:
            # escalated or any other verdict
            auto_action = "escalated"
            needs_user_input = False

        self.cases_auto_diagnosed += 1

        return AutoDiagnosis(
            case_id=case_id,
            complaint=complaint,
            verdict=verdict,
            rationale=result.get("rationale", ""),
            domain=result.get("symptom", {}).get("domain", "unknown"),
            severity=result.get("symptom", {}).get("severity", "medium"),
            confidence=result.get("symptom", {}).get("confidence", 0.0),
            needs_user_input=needs_user_input,
            auto_action=auto_action,
            fixes=list(result.get("fixes", [])),
            guidance=list(result.get("guidance", [])),
            fixes_applied=list(result.get("fixes_applied", [])),
            guidance_steps=list(result.get("guidance_steps", [])),
            escalation_summary=result.get("escalation_summary"),
            clarification_questions=list(result.get("clarification_questions", [])),
            probe_results=list(result.get("probe_results", [])),
            recall=result.get("recall", {}),
            sources_cited=list(result.get("sources_cited", [])),
            traceability_rate=float(result.get("traceability_rate", 0.0)),
            turn_duration_ms=int(result.get("turn_duration_ms", 0)),
            uncertainty=result.get("uncertainty", {}),
            lingual=result.get("lingual", {}),
            backtracks=int(result.get("backtracks", 0)),
            self_corrections=int(result.get("self_corrections", 0)),
            kill_switch_active=bool(result.get("kill_switch_active", False)),
        )

    # ------------------------------------------------------------------
    # Local-device auto-probing (auto scan)
    # ------------------------------------------------------------------

    def scan_local_device_once(self) -> List[Dict[str, Any]]:
        """
        Run the safe auto-scan probes on the local device once.

        Returns a list of probe findings. Each finding has probe, success,
        output, error, and anomaly (True when the probe found a real
        problem worth diagnosing). Never runs destructive or opt-in
        physical probes — only read-only local-state probes.
        """
        findings: List[Dict[str, Any]] = []
        for probe_type in AUTO_SCAN_PROBES:
            try:
                probe_result = self.t3.execute_probe(
                    probe_type, case_id="auto_scan"
                )
            except Exception as exc:  # never crash the auto scan on one probe
                findings.append(
                    {
                        "probe": probe_type,
                        "success": False,
                        "output": "",
                        "error": f"probe raised {type(exc).__name__}: {exc}",
                        "anomaly": True,
                    }
                )
                continue

            output = probe_result.output or ""
            error = probe_result.error or ""
            anomaly = bool(
                (not probe_result.success)
                or any(kw.lower() in (output + " " + error).lower()
                       for kw in ANOMALY_KEYWORDS.get(probe_type, []))
            )

            findings.append(
                {
                    "probe": probe_type,
                    "success": bool(probe_result.success),
                    "output": output,
                    "error": error,
                    "anomaly": anomaly,
                }
            )

        self.anomalies_detected += sum(1 for f in findings if f.get("anomaly"))
        return findings

    def auto_scan_and_diagnose(
        self,
        max_cases: int = 5,
        user_consent_for_destructive: bool = False,
    ) -> List[AutoDiagnosis]:
        """
        Auto-scan the local device once and auto-diagnose every anomaly.

        For each anomalous probe, builds a complaint from the probe output
        and runs diagnose_complaint(). Returns one AutoDiagnosis per
        diagnosed anomaly. If no anomalies are found, returns an empty list
        (the device is healthy — Ken found nothing to fix).
        """
        diagnoses: List[AutoDiagnosis] = []
        findings = self.scan_local_device_once()
        for finding in findings:
            if not finding.get("anomaly"):
                continue
            if len(diagnoses) >= max_cases:
                break
            probe_type = finding["probe"]
            output = finding.get("output", "") or ""
            error = finding.get("error", "") or ""
            complaint = (
                f"Local device auto-detected issue: {probe_type} reported "
                f"{(error or output).strip() or 'anomaly'}"
            )
            diagnosis = self.diagnose_complaint(
                complaint=complaint,
                user_consent_for_destructive=user_consent_for_destructive,
            )
            diagnosis.auto_action = "scanned"
            diagnoses.append(diagnosis)

        return diagnoses

    def run_continuous_scan(
        self,
        interval_seconds: Optional[int] = None,
        max_cases_per_scan: int = 5,
        user_consent_for_destructive: bool = False,
    ) -> int:
        """
        Continuous background auto-scan loop (replaces manual input loop).

        Repeatedly: auto-probe the local device → auto-diagnose anomalies →
        report → sleep. Runs until interrupted (KeyboardInterrupt) or
        stop() is called. Safe for headless/consumer use: no input()
        prompts, all safety guardrails enforced.

        Returns the number of scan cycles completed.
        """
        interval = interval_seconds or self.scan_interval_seconds
        self._running = True
        cycles = 0

        print("=" * 60)
        print("  Ken Auto Agent  -  Autonomous Technical Troubleshooting")
        print("  Built from scratch  |  Offline-first  |  No auth  |  Free")
        print("=" * 60)
        print(f"Auto scan interval: {interval}s  "
              f"Region: {self.region}  "
              f"Auto-resolve: {'on' if self.auto_resolve else 'off'}")
        print("Ctrl-C to stop. Ken auto-probes the local device and")
        print("auto-diagnoses any issue he finds — no typing required.\n")

        try:
            while self._running:
                cycles += 1
                print(f"--- Auto scan cycle {cycles} ---")
                diagnoses = self.auto_scan_and_diagnose(
                    max_cases=max_cases_per_scan,
                    user_consent_for_destructive=user_consent_for_destructive,
                )
                if not diagnoses:
                    print("No issues detected. Device looks healthy.\n")
                else:
                    for d in diagnoses:
                        self.report_diagnosis(d)
                        print()

                if self._running:
                    # Sleep in small increments so stop() is responsive.
                    elapsed = 0.0
                    step = 1.0
                    while self._running and elapsed < interval:
                        time.sleep(step)
                        elapsed += step
        except KeyboardInterrupt:
            print("\nAuto scan stopped by user.")
        finally:
            self._running = False
            self.memory.save()
            print(f"Auto agent stopped. Cycles: {cycles}, "
                  f"auto-diagnosed cases: {self.cases_auto_diagnosed}, "
                  f"anomalies detected: {self.anomalies_detected}.")

        return cycles

    def stop(self) -> None:
        """Request the continuous scan loop to stop on its next iteration."""
        self._running = False

    # ------------------------------------------------------------------
    # Reporting
    # ------------------------------------------------------------------

    @staticmethod
    def report_diagnosis(diagnosis: AutoDiagnosis) -> None:
        """Print one auto-diagnosis in plain, human language."""
        print("-" * 60)
        print(f"Case: {diagnosis.case_id}")
        print(f"Complaint: {diagnosis.complaint}")
        print(f"Domain: {diagnosis.domain}  "
              f"Severity: {diagnosis.severity}  "
              f"Confidence: {diagnosis.confidence:.2f}")
        print(f"Verdict: {diagnosis.verdict.upper()}")
        print(f"Auto action: {diagnosis.auto_action}")
        print(f"Reason: {diagnosis.rationale}")
        print()

        if diagnosis.fixes_applied:
            print("Safe fixes Ken applied:")
            for i, fix in enumerate(diagnosis.fixes_applied, 1):
                print(f"  {i}. {fix}")
            print()

        if diagnosis.guidance_steps:
            print("What to do:")
            for i, step in enumerate(diagnosis.guidance_steps, 1):
                print(f"  {i}. {step}")
            print()

        if diagnosis.clarification_questions:
            print("Ken needs more information before he can proceed:")
            for i, q in enumerate(diagnosis.clarification_questions, 1):
                print(f"  {i}. {q}")
            print("Re-run Ken with your answers to continue.\n")

        if diagnosis.escalation_summary:
            print("Escalation summary (contact a technician):")
            print(diagnosis.escalation_summary)
            print()

        if diagnosis.probe_results:
            print("Checks performed:")
            for p in diagnosis.probe_results:
                status = "OK" if p.get("success") else f"BLOCKED ({p.get('error')})"
                print(f"  - {p.get('probe')}: {status}")
            print()

        if diagnosis.sources_cited:
            print("Sources (every fact traceable): "
                  f"{', '.join(diagnosis.sources_cited)}")
        print(f"Traceability: {diagnosis.traceability_rate*100:.0f}%  "
              f"Turn time: {diagnosis.turn_duration_ms} ms")
        print("-" * 60)
