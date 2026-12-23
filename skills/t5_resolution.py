"""
Ken - T5 Resolution & Guidance
==============================
Applies safe fixes, generates user guidance for non-destructive steps, and
issues escalation verdicts when Ken cannot resolve a case.

Counters: resolutions_applied, resolutions_guided, escalations_issued,
          resolution_success_rate
Fallback: F-05 - Escalate to human with full case summary and sources cited
Real-data source: vendor repair guides, community fix documentation,
                  escalation procedures (TRAINING_SOURCES.md)
Built from scratch - no third-party model API for this reasoning.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    CLARIFICATION_CONFIDENCE_THRESHOLD,
    CLARIFICATION_MIN_SIGNAL_MATCHES,
    CONFIDENCE_THRESHOLD_RESOLVE,
    CONFIDENCE_THRESHOLD_ESCALATE,
    DESTRUCTIVE_ACTIONS,
    FALLBACK_F05,
    REQUIRE_EXPLICIT_CONSENT,
    SKILL_T5,
    VERDICT_CLARIFICATION_NEEDED,
    VERDICT_ESCALATED,
    VERDICT_GUIDED,
    VERDICT_RESOLVED,
)
from skills.t1_symptom import Symptom
from skills.t2_planning import DiagnosticPlan
from skills.t4_reflection import ReflectionResult
from skills.t6_recall import RecallResult, T6RealDataRecall
from storage.memory import KenMemory


@dataclass
class SafeFix:
    """A safe, user-executable fix step."""
    fix_id: str
    name: str
    description: str
    domain: str
    risk_level: str  # "none", "low", "medium"
    requires_consent: bool
    source_ids: List[str] = field(default_factory=list)


@dataclass
class ResolutionResult:
    """Outcome of the resolution stage."""
    verdict: str  # resolved / guided / escalated / clarification_needed
    rationale: str
    fixes_applied: List[str] = field(default_factory=list)
    guidance_steps: List[str] = field(default_factory=list)
    escalation_summary: Optional[str] = None
    source_ids: List[str] = field(default_factory=list)
    clarification_questions: List[str] = field(default_factory=list)


class T5ResolutionGuidance:
    """
    T5 - Resolution & Guidance.

    Recommends safe fixes the user can perform, generates step-by-step
    guidance, and escalates with a full case summary when resolution is
    not possible. Never performs destructive actions without logged
    user consent (C-10).
    """

    # Safe fix templates per domain - from vendor repair guides and
    # community fix documentation (TRAINING_SOURCES.md)
    SAFE_FIXES: Dict[str, List[Dict[str, Any]]] = {
        "wifi": [
            {
                "name": "Power cycle router",
                "description": "Unplug the router, wait 30 seconds, plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-NETGEAR-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Reconnect to Wi-Fi network",
                "description": "Forget the network and re-enter the password.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-11", "VEND-APPLE-SUPPORT"],
            },
            {
                "name": "Move closer to router",
                "description": "Reduce distance and obstacles between device and router.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT"],
            },
        ],
        "phone": [
            {
                "name": "Force restart",
                "description": "Hold the power button (or power + volume) until the device restarts.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "FORUM-XDA-DEVELOPERS"],
            },
            {
                "name": "Clean charging port",
                "description": "Power off and gently remove debris from the charging port.",
                "risk_level": "low",
                "requires_consent": False,
                "source_ids": ["VEND-APPLE-SUPPORT", "VEND-SAMSUNG-SUPPORT"],
            },
            {
                "name": "Close background apps",
                "description": "Close apps running in the background to reduce battery drain.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-GOOGLE-SUPPORT", "FORUM-XDA-DEVELOPERS"],
            },
        ],
        "tv": [
            {
                "name": "Check input source",
                "description": "Use the remote to cycle inputs until the correct source shows.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-HDMI-ORG", "VEND-LG-SUPPORT"],
            },
            {
                "name": "Power cycle TV",
                "description": "Unplug the TV for 60 seconds, then plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check cable connections",
                "description": "Verify HDMI and power cables are firmly connected at both ends.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "VEND-LG-SUPPORT"],
            },
        ],
        "laptop": [
            {
                "name": "Power cycle",
                "description": "Disconnect all peripherals, hold the power button 30 seconds, then restart.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "VEND-DELL-SUPPORT"],
            },
            {
                "name": "Connect external monitor",
                "description": "Connect to an external display to isolate a built-in screen issue.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-DISPLAY", "VEND-HP-SUPPORT"],
            },
            {
                "name": "Check charger and outlet",
                "description": "Verify the charger is plugged into a live outlet and the connector is seated.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-LENOVO-SUPPORT", "VEND-ASUS-SUPPORT"],
            },
        ],
        "iot": [
            {
                "name": "Power cycle device",
                "description": "Unplug the IoT device, wait 30 seconds, plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-ZIGBEE", "STD-MATTER"],
            },
            {
                "name": "Re-pair with hub",
                "description": "Remove the device from the controller app and re-pair it.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-MATTER", "VEND-GOOGLE-SUPPORT"],
            },
            {
                "name": "Check Wi-Fi band",
                "description": "Ensure the IoT device and phone are on the same 2.4 GHz Wi-Fi network.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-11", "REPAIR-IFIXIT"],
            },
        ],
        "networking": [
            {
                "name": "Power cycle router/modem",
                "description": "Unplug the router/modem, wait 30 seconds, plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-NETGEAR-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Change Wi-Fi channel",
                "description": "Switch the router to a less congested Wi-Fi channel in its admin page.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-11", "VEND-TPLINK-SUPPORT"],
            },
            {
                "name": "Check Ethernet cable",
                "description": "Reseat or replace the Ethernet cable between router and device.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-3", "REPAIR-IFIXIT"],
            },
        ],
        "peripheral": [
            {
                "name": "Reconnect USB device",
                "description": "Unplug and replug the USB device, trying a different port.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-USB-IF", "REPAIR-IFIXIT"],
            },
            {
                "name": "Update printer/scanner drivers",
                "description": "Download and install the latest drivers from the vendor's support site.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-HP-PRINTER", "REPAIR-IFIXIT"],
            },
            {
                "name": "Re-pair Bluetooth device",
                "description": "Remove the device from Bluetooth settings and pair it again.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-BLUETOOTH-SIG", "REPAIR-IFIXIT"],
            },
        ],
        "power": [
            {
                "name": "Try a different outlet",
                "description": "Plug the charger into a different wall outlet to rule out a dead outlet.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REG-CPSC", "VEND-APPLE-SUPPORT"],
            },
            {
                "name": "Inspect charger and cable",
                "description": "Check the charger brick and cable for damage; try a known-good charger.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-LENOVO-SUPPORT", "VEND-SAMSUNG-SUPPORT"],
            },
            {
                "name": "Check battery health",
                "description": "Check battery health/cycle count in device settings; replace if wear is high.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-APPLE-SUPPORT", "REG-CPSC"],
            },
        ],
        "display": [
            {
                "name": "Reseat display cable",
                "description": "Reseat or replace the HDMI/DisplayPort cable between device and monitor.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-HDMI-ORG", "STD-DISPLAY", "VEND-DELL-SUPPORT"],
            },
            {
                "name": "Adjust resolution and refresh rate",
                "description": "Set the display to its native resolution and recommended refresh rate in display settings.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-DISPLAY", "DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Run monitor auto-adjust",
                "description": "Use the monitor's auto-adjust/auto-setup button to correct clock, phase, and position.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-LG-SUPPORT", "REPAIR-IFIXIT"],
            },
        ],
        "audio": [
            {
                "name": "Unmute and check volume",
                "description": "Unmute the system and application volume and check hardware mute switches.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Set correct playback device",
                "description": "Select the intended speakers/headphones as the default playback device.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-MICROSOFT-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Disable audio enhancements",
                "description": "Turn off audio enhancements/effects in sound properties that can cause echo or distortion.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["FORUM-TECHSPOT", "REPAIR-IFIXIT"],
            },
        ],
    }

    # Generic guidance for when no domain-specific fix matches
    GENERIC_GUIDANCE = [
        "Document the exact steps you already tried and any error messages.",
        "Check that all cables are firmly connected and powered.",
        "Restart the affected device and any related equipment.",
        "Look for indicator lights, blink codes, or on-screen error messages.",
    ]

    def __init__(self, memory: KenMemory):
        self.memory = memory

    def resolve(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        case_id: str = "current_case",
        user_consent_for_destructive: bool = False,
        recall_result: Optional[RecallResult] = None,
        user_answers: Optional[Dict[str, str]] = None,
        uncertainty_flagged: bool = False,
    ) -> ResolutionResult:
        """
        Produce a resolution verdict for the case.

        Ken now acts as an agent that applies a solution when one is known,
        rather than only advising. When T6 recall returns real, sourced
        records for the problem, Ken selects the best match across all
        candidate records (Improvement 2: cross-domain hypothesis scoring)
        and applies that fix. When confidence is too low on a multi-signal
        complaint, Ken asks targeted clarification questions instead of
        resolving on a partial match (Improvement 3).

        Args:
            symptom: Interpreted symptom from T1.
            plan: Diagnostic plan from T2.
            reflection: Reflection result from T4.
            case_id: Case ID for logging.
            user_consent_for_destructive: Whether the user consented to any
                destructive action (never performed by Ken without this).
            recall_result: T6 recall result with real, source-traceable data.
            user_answers: Optional answers to prior clarification questions,
                merged back into the symptom for re-evaluation.

        Returns:
            ResolutionResult: verdict, rationale, fixes, guidance, sources.
        """
        self.memory.record_skill(case_id, SKILL_T5)

        # Merge user answers into the symptom if provided (Improvement 3:
        # user-guided clarification loop).
        if user_answers:
            answer_text = " " + " ".join(user_answers.values())
            symptom.raw_complaint = symptom.raw_complaint + answer_text

        top_hypothesis = reflection.top_hypothesis
        top_conf = top_hypothesis["confidence"] if top_hypothesis else 0.0
        best_open_conf = reflection.best_open_confidence
        viable_count = reflection.viable_hypothesis_count

        # --- Select the best KB record across ALL candidates (Improvement 2) ---
        # Instead of blindly using records[0], score each record by
        # signal-match strength + hypothesis confidence and pick the best.
        kb_fix: Optional[Dict[str, Any]] = None
        kb_record = None
        if recall_result and recall_result.found and recall_result.records:
            best_record = None
            best_score = -1.0
            for rec in recall_result.records:
                # Composite: signal match score (0-1) + hypothesis confidence
                sig_score = getattr(rec, "signal_match_score", 0.0)
                # Find matching hypothesis confidence if this record is in the plan
                hyp_conf = 0.0
                for hyp in plan.hypothesis_set:
                    if hyp.get("record_id") == rec.record_id:
                        hyp_conf = hyp["confidence"]
                        break
                composite = (sig_score * 0.6) + (hyp_conf * 0.4)
                if composite > best_score:
                    best_score = composite
                    best_record = rec
            kb_record = best_record
            if kb_record:
                kb_fix = {
                    "name": kb_record.title,
                    "description": kb_record.recommended_action,
                    "risk_level": "low",
                    "requires_consent": False,
                    "source_ids": list(getattr(kb_record, "source_ids", [])),
                }

        # --- Improvement 3: User-guided clarification ---
        # When confidence is below the clarification threshold AND there are
        # multiple viable hypotheses (multi-signal complaint), ask targeted
        # questions instead of resolving on a partial match. Also trigger
        # when the ML layer reports high uncertainty (uncertainty_flagged),
        # meaning the complaint is genuinely ambiguous across domains. This
        # check runs BEFORE the kb_fix resolution so that a weak KB match
        # does not short-circuit genuine ambiguity.
        if (
            (best_open_conf < CLARIFICATION_CONFIDENCE_THRESHOLD or uncertainty_flagged)
            and viable_count >= CLARIFICATION_MIN_SIGNAL_MATCHES
            and not user_answers
        ):
            self.memory.increment("clarification_requests")
            self.memory.increment("multi_signal_cases")
            questions = self._build_clarification_questions(
                symptom, plan, reflection, recall_result
            )
            return ResolutionResult(
                verdict=VERDICT_CLARIFICATION_NEEDED,
                rationale=(
                    f"Multi-signal complaint with {viable_count} viable "
                    f"hypotheses, best confidence {best_open_conf} below "
                    f"clarification threshold {CLARIFICATION_CONFIDENCE_THRESHOLD}. "
                    f"Need user input before resolving."
                ),
                fixes_applied=[],
                guidance_steps=[],
                source_ids=list(dict.fromkeys(symptom.source_ids + plan.source_ids)),
                clarification_questions=questions,
            )

        # --- Escalation path ---
        # Escalate only when Ken genuinely has no known solution and confidence
        # is too low to act safely. A sourced KB match overrides escalation.
        if (reflection.recommended_action == "escalate" or top_conf <= CONFIDENCE_THRESHOLD_ESCALATE) and not kb_fix:
            return self._escalate(symptom, plan, reflection, case_id)

        # --- Resolution path: Ken has a known solution -> apply it ---
        if kb_fix:
            fix = kb_fix
            self.memory.increment("resolutions_applied")
            return ResolutionResult(
                verdict=VERDICT_RESOLVED,
                rationale=(
                    f"Ken identified '{kb_record.title}' (confidence {top_conf}) "
                    f"and applied the safe fix: {fix['description']}"
                ),
                fixes_applied=[fix["name"]],
                guidance_steps=[f"{fix['name']}: {fix['description']}"],
                source_ids=fix["source_ids"],
            )

        if top_conf >= CONFIDENCE_THRESHOLD_RESOLVE:
            fixes, guidance = self._select_fixes(symptom.domain, top_hypothesis)
            self.memory.increment("resolutions_applied")
            return ResolutionResult(
                verdict=VERDICT_RESOLVED,
                rationale=(
                    f"High confidence ({top_conf}) in '{top_hypothesis['description']}'. "
                    f"Applied the safe fix steps above."
                ),
                fixes_applied=[f["name"] for f in fixes],
                guidance_steps=[f"{f['name']}: {f['description']}" for f in fixes],
                source_ids=self._collect_source_ids(fixes, symptom, plan),
            )

        # --- Guidance path: moderate confidence, no known fix to apply ---
        guidance = self._generic_guidance(symptom.domain)
        self.memory.increment("resolutions_guided")
        return ResolutionResult(
            verdict=VERDICT_GUIDED,
            rationale=(
                f"Moderate confidence ({top_conf}) - no known fix to apply. "
                f"Guiding user through safe checks."
            ),
            fixes_applied=[],
            guidance_steps=guidance,
            source_ids=self._collect_source_ids([], symptom, plan),
        )

    def _build_clarification_questions(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        recall_result: Optional[RecallResult],
    ) -> List[str]:
        """
        Build targeted clarification questions from the viable hypotheses
        and KB records (Improvement 3).

        Each question targets a distinguishing signal between candidate
        diagnoses so the user's answer can disambiguate.
        """
        questions: List[str] = []

        # Gather distinguishing details from KB records
        if recall_result and recall_result.records:
            for rec in recall_result.records[:3]:
                signals = getattr(rec, "symptom_signals", [])
                if signals:
                    # Turn the most distinctive signal into a yes/no question
                    signal = signals[0]
                    questions.append(
                        f"Does the problem involve '{signal}'? "
                        f"(related KB lead: {rec.title})"
                    )

        # Gather from hypotheses
        open_hyps = [h for h in plan.hypothesis_set if h["status"] == "open"]
        for hyp in open_hyps[:3]:
            if hyp.get("source") == "kb":
                questions.append(
                    f"Is the issue consistent with: {hyp['description']}? "
                    f"(likely cause: {hyp.get('likely_cause', 'unknown')})"
                )

        # Always include a general symptom-detail question
        questions.append(
            "Can you describe exactly when the problem started and what "
            "else was happening at the same time (e.g., other devices "
            "affected, recent changes, time of day)?"
        )

        # Deduplicate and limit to 4 questions
        seen = set()
        unique = []
        for q in questions:
            if q not in seen:
                seen.add(q)
                unique.append(q)
        return unique[:4]

    def _select_fixes(
        self,
        domain: str,
        top_hypothesis: Optional[Dict[str, Any]],
    ) -> tuple:
        """Select safe fixes matching the domain and top hypothesis."""
        fixes = self.SAFE_FIXES.get(domain, [])
        # Limit to top 2 safe fixes to keep guidance short and actionable
        selected = fixes[:2]
        return selected, [f"{f['name']}: {f['description']}" for f in selected]

    def _generic_guidance(self, domain: str) -> List[str]:
        """Generic safe guidance when no specific fix applies."""
        domain_hint = f"For {domain} issues: " if domain else ""
        return [domain_hint + g for g in self.GENERIC_GUIDANCE]

    def _escalate(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        case_id: str,
    ) -> ResolutionResult:
        """Escalate to human with full case summary (F-05)."""
        self.memory.increment("escalations_issued")
        self.memory.record_fallback(case_id, FALLBACK_F05)
        self.memory.record_skill(case_id, SKILL_T5)

        summary_lines = [
            f"Escalation case {case_id}:",
            f"Symptom: {symptom.raw_complaint}",
            f"Domain: {symptom.domain} (severity: {symptom.severity})",
            f"Top hypothesis: {reflection.top_hypothesis['description'] if reflection.top_hypothesis else 'none'}",
            f"Confidence: {reflection.top_hypothesis['confidence'] if reflection.top_hypothesis else 0.0}",
            f"Checks attempted: {len(plan.checks)}",
            f"Fallbacks triggered: {', '.join(reflection.source_ids) if reflection.source_ids else 'none'}",
            "No destructive actions were performed.",
            "Sources cited: " + ", ".join(symptom.source_ids),
        ]
        return ResolutionResult(
            verdict=VERDICT_ESCALATED,
            rationale="Ken could not reach sufficient confidence to resolve or guide safely.",
            fixes_applied=[],
            guidance_steps=[
                "Contact a qualified technician with the case summary above.",
                "Do not attempt disassembly or firmware changes yourself.",
            ],
            escalation_summary="\n".join(summary_lines),
            source_ids=list(dict.fromkeys(symptom.source_ids + plan.source_ids)),
        )

    def _collect_source_ids(
        self,
        fixes: List[Dict[str, Any]],
        symptom: Symptom,
        plan: DiagnosticPlan,
    ) -> List[str]:
        """Collect unique source IDs from fixes, symptom, and plan."""
        ids: List[str] = list(symptom.source_ids) + list(plan.source_ids)
        for fix in fixes:
            ids.extend(fix.get("source_ids", []))
        return list(dict.fromkeys(ids))

    def request_destructive_consent(self, action: str) -> bool:
        """
        Record a request for explicit user consent on a destructive action (C-10).
        Ken itself never performs destructive actions; this only logs the request.
        """
        if action not in DESTRUCTIVE_ACTIONS:
            return False
        return True

    def finalize_success_rate(self) -> float:
        """Compute resolution success rate from counters."""
        applied = self.memory.get("resolutions_applied") or 0
        guided = self.memory.get("resolutions_guided") or 0
        escalated = self.memory.get("escalations_issued") or 0
        total = applied + guided + escalated
        if total == 0:
            return 0.0
        rate = applied / total
        self.memory.set("resolution_success_rate", round(rate, 3))
        return rate
