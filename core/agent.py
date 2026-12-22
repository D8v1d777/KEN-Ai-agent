"""
Ken - Agent Orchestration Layer
===============================
Owns the diagnostic loop state for each case:

1. Receives symptom input.
2. T1 -> structured symptom + hypothesis set.
3. T2 -> ordered diagnostic plan.
4. Loop: T3 probe -> T4 evidence weighing -> confidence update
   -> continue / pivot / conclude.
5. T5 -> resolve (safe fix), guide user, or escalate.
6. Writes counters and case record to MEMORY.md.

This is Ken's own brain: observe -> plan -> act -> reflect -> resolve.
No third-party model API is used in the reasoning path (C-01, NF-01).

Built from scratch.
"""

import math
import time
from typing import Any, Dict, List, Optional, Tuple

from core.config import (
    CLARIFICATION_CONFIDENCE_THRESHOLD,
    CLARIFICATION_MIN_SIGNAL_MATCHES,
    CONFIDENCE_THRESHOLD_ESCALATE,
    CONFIDENCE_THRESHOLD_RESOLVE,
    DOMAINS,
    FALLBACK_F04,
    SKILL_T1,
    SKILL_T2,
    SKILL_T3,
    SKILL_T4,
    SKILL_T5,
    SKILL_T6,
    VERDICT_CLARIFICATION_NEEDED,
)
from skills.t1_symptom import Symptom, T1SymptomInterpretation
from skills.t2_planning import DiagnosticCheck, DiagnosticPlan, T2DiagnosticPlanning
from skills.t3_execution import ProbeResult, T3LocalExecution
from skills.t4_reflection import ReflectionResult, T4EvidenceReasoning
from skills.t5_resolution import ResolutionResult, T5ResolutionGuidance
from skills.t6_recall import RecallResult, T6RealDataRecall
from skills.t7_ml import KenML
from skills.t8_lingual import KenLingual
from knowledge.kb import KB as kb_store
from storage.memory import KenMemory


class KenAgent:
    """
    Ken's agentic orchestration layer.

    Runs the closed observe -> plan -> act -> reflect -> resolve loop
    for every technical case, with counters, fallbacks, confidence
    tracking, and source traceability at each stage.
    """

    MAX_PROBE_ROUNDS = 6  # safety bound on the act/reflect loop

    def __init__(self, memory: KenMemory):
        self.memory = memory
        self.t1 = T1SymptomInterpretation(memory)
        self.t2 = T2DiagnosticPlanning(memory)
        self.t3 = T3LocalExecution(memory)
        self.t4 = T4EvidenceReasoning(memory)
        self.t5 = T5ResolutionGuidance(memory)
        self.t6 = T6RealDataRecall(memory)

        # T7 ML layer — fit on the real knowledge base (pure Python, C-01)
        self.ml = KenML(memory)
        self.ml.fit(kb_store)

        # T8 linguistic layer
        self.lingual = KenLingual(
            memory,
            domain_keywords=self.t1.DOMAIN_KEYWORDS,
        )

    # ------------------------------------------------------------------
    # Public entry point
    # ------------------------------------------------------------------
    def diagnose(
        self,
        raw_complaint: str,
        case_id: Optional[str] = None,
        domain_hint: Optional[str] = None,
        user_consent_for_destructive: bool = False,
        user_answers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """
        Run one full diagnostic turn for a user complaint.

        Supports the user-guided clarification loop (Improvement 3): if a
        prior turn returned ``verdict: clarification_needed``, pass the
        user's answers via ``user_answers`` and Ken will re-evaluate with
        the new information merged into the complaint.

        Returns a result dict with verdict, rationale, guidance, fixes,
        sources, and case metrics. When ``verdict`` is
        ``clarification_needed``, ``clarification_questions`` lists the
        questions to ask the user.
        """
        start_ms = time.monotonic()
        if case_id is None:
            case_id = f"case_{int(start_ms * 1000)}"

        # Merge clarification answers into the complaint before T1 so the
        # symptom (and domain) can be re-interpreted with the new information
        # (Improvement 3: user-guided clarification loop).
        if user_answers:
            answer_text = " " + " ".join(user_answers.values())
            raw_complaint = raw_complaint + answer_text

        # ---- 1. OBSERVE ----
        symptom = self.t1.interpret(raw_complaint)
        if domain_hint:
            symptom.domain = domain_hint

        # ---- T7: ML domain classification (corroborates/corrects T1) ----
        ml_domain, ml_confidence, ml_probs = self.ml.classify_domain(raw_complaint)
        uncertainty_entropy = self._shannon_entropy(ml_probs)
        max_entropy = math.log(len(ml_probs)) if ml_probs else 0.0
        uncertainty_flagged = (
            max_entropy > 0.0
            and (uncertainty_entropy / max_entropy) > 0.5
        )

        domain_overridden = False
        if (
            domain_hint is None
            and symptom.confidence < 0.4
            and ml_confidence > symptom.confidence
            and ml_domain != "unknown"
        ):
            # ML is more confident than T1: adopt the ML domain. This is a
            # genuine correction, not a fabricated confidence score — the
            # value is a softmax probability from Ken's own Naive Bayes
            # classifier trained on the real KB (C-01, C-08).
            symptom.domain = ml_domain
            symptom.confidence = min(0.95, ml_confidence)
            domain_overridden = True

        # ---- T8: linguistic analysis (urgency, technical terms) ----
        lingual_early = self.lingual.analyze(
            raw_complaint, guidance_steps=[], locale="en"
        )
        urgency = lingual_early.urgency
        technical_terms = lingual_early.technical_terms

        # Urgency-informed severity triage (rule-based; never fakes confidence)
        if urgency.label == "critical" and symptom.severity in ("low", "medium"):
            symptom.severity = "high"
        elif urgency.label == "high" and symptom.severity == "low":
            symptom.severity = "medium"

        # Register the case in memory (after T7/T8 so domain/severity are final)
        self.memory.new_case(raw_complaint, symptom.domain, symptom.severity)
        self.memory.case_records[-1]["case_id"] = case_id
        if uncertainty_flagged:
            self.memory.increment("uncertainty_flags")

        # T6: recall real data for this domain (known issues, error codes).
        # When clarification answers are provided (Improvement 3), the user's
        # answers may introduce signals from a different domain than T1
        # originally assigned, so search all domains to avoid missing the
        # correct cross-domain record (Improvement 2).
        if user_answers:
            all_records: List[Any] = []
            all_source_ids: List[str] = []
            for d in DOMAINS:
                r = self.t6.recall(d, raw_complaint, case_id)
                if r.found:
                    all_records.extend(r.records)
                    all_source_ids.extend(r.source_ids)
            from skills.t6_recall import RecallResult as _RR
            recall = _RR(
                found=len(all_records) > 0,
                records=all_records,
                source_ids=list(dict.fromkeys(all_source_ids)),
                traceable=len(all_records) > 0,
            )
        else:
            recall = self.t6.recall(symptom.domain, raw_complaint, case_id)

        # ---- 2. PLAN ----
        plan = self.t2.plan(symptom, recall_records=[r.__dict__ for r in recall.records] if recall.found else None)

        # ---- 3-4. ACT / REFLECT loop with bounded backtracking ----
        reflection: Optional[ReflectionResult] = None
        probe_results: List[ProbeResult] = []
        rounds = 0
        next_check_index = 0
        executed_probes: set[str] = set()
        failed_probes: set[str] = set()
        backtracks = 0
        self_corrections = 0
        max_backtrack_passes = 2

        # Per-case reflection counter (stall detection is per-case, not global)
        self.t4._reflection_count = 0

        while True:
            check, next_check_index = self._pick_next_check(
                plan,
                next_check_index,
                executed_probes,
                failed_probes,
                probe_results,
            )

            if check is None:
                # Current pass exhausted: conclude, or backtrack once to try
                # alternative hypotheses instead of stalling.
                if (
                    reflection is None
                    or reflection.recommended_action in ("resolve", "escalate")
                ):
                    break
                if (
                    backtracks < max_backtrack_passes
                    and rounds < self.MAX_PROBE_ROUNDS
                ):
                    # Agentic backtracking: re-open ruled-out hypotheses and
                    # re-order remaining checks cheapest-first/safest-first so
                    # alternative hypotheses get probed (avoids an F-04 stall).
                    plan = self.t4.reset_to_safe_checklist(plan, case_id)
                    self.memory.increment("backtracks_triggered")
                    backtracks += 1
                    next_check_index = 0
                    continue
                break  # no more safe paths -> conclude with guidance/escalation

            rounds += 1

            # ACT: execute the probe (T3)
            probe_result = self.t3.execute_probe(
                check.probe_type or "adapter_status",
                case_id=case_id,
            )
            executed_probes.add(f"probe_{probe_result.probe_type}")
            probe_results.append(probe_result)

            if not probe_result.success:
                # F-03: unsafe/failed probe -> log, try alternative checks
                self.memory.record_fallback(case_id, FALLBACK_F04)
                continue

            # REFLECT: weigh evidence (T4)
            plan = self.t4.apply_evidence(plan, probe_result, case_id)
            reflection = self.t4.reflect(plan, symptom, case_id)

            if reflection.recommended_action in ("resolve", "escalate"):
                break

        # ---- Self-correction: re-interpret when stuck and uncertain ----
        top_conf = (
            reflection.top_hypothesis["confidence"]
            if reflection and reflection.top_hypothesis
            else 0.0
        )
        if (
            self_corrections < 1
            and uncertainty_flagged
            and top_conf < CONFIDENCE_THRESHOLD_ESCALATE
        ):
            # Re-interpret the complaint with the extracted technical terms
            # and the ML domain hint, re-plan, and run one final bounded
            # pass instead of forcing a wrong guess (C-08).
            augmented = raw_complaint
            if technical_terms:
                augmented += " " + " ".join(technical_terms)
            corrected = self.t1.interpret(augmented)
            if (
                domain_hint is None
                and ml_confidence > corrected.confidence
                and ml_domain != "unknown"
            ):
                corrected.domain = ml_domain
                corrected.confidence = min(0.95, ml_confidence)
            symptom = corrected
            self_corrections += 1
            self.memory.increment("self_corrections")
            self.memory.increment("uncertainty_flags")

            plan = self.t2.plan(symptom)
            rounds_budget = 3
            rounds_used = 0
            next_check_index = 0
            executed_probes = set()
            failed_probes = set()
            self.t4._reflection_count = 0
            while rounds_used < rounds_budget:
                check, next_check_index = self._pick_next_check(
                    plan,
                    next_check_index,
                    executed_probes,
                    failed_probes,
                    probe_results,
                )
                if check is None:
                    break
                rounds_used += 1

                probe_result = self.t3.execute_probe(
                    check.probe_type or "adapter_status", case_id=case_id
                )
                executed_probes.add(f"probe_{probe_result.probe_type}")
                probe_results.append(probe_result)
                if not probe_result.success:
                    self.memory.record_fallback(case_id, FALLBACK_F04)
                    continue

                plan = self.t4.apply_evidence(plan, probe_result, case_id)
                reflection = self.t4.reflect(plan, symptom, case_id)
                if reflection.recommended_action in ("resolve", "escalate"):
                    break

        # ---- 5. RESOLVE ----
        resolution = self.t5.resolve(
            symptom,
            plan,
            reflection or self._empty_reflection(),
            case_id,
            user_consent_for_destructive=user_consent_for_destructive,
            recall_result=recall,
            user_answers=user_answers,
            uncertainty_flagged=uncertainty_flagged,
        )

        # ---- T8: linguistic analysis with real guidance steps ----
        lingual = self.lingual.analyze(
            raw_complaint,
            guidance_steps=resolution.guidance_steps,
            locale="en",
        )

        # ---- 6. RECORD ----
        elapsed_ms = int((time.monotonic() - start_ms) * 1000)
        trace_rate = self.t6.compute_traceability_rate()

        ram_loaded = self.memory.get("ram_loaded_mb") or 0.0
        ram_baseline = self.memory.get("ram_baseline_mb") or 0.0

        self.memory.finalize_case(
            case_id,
            resolution.verdict,
            resolution.rationale,
            trace_rate,
            elapsed_ms,
            ram_baseline,
            ram_loaded,
            user_consent_for_destructive=user_consent_for_destructive,
            destructive_action_taken=False,
        )

        self.memory.set("diagnostic_turn_median_ms", elapsed_ms)

        return {
            "case_id": case_id,
            "symptom": {
                "domain": symptom.domain,
                "device_type": symptom.device_type,
                "severity": symptom.severity,
                "confidence": symptom.confidence,
                "ml_domain": ml_domain,
                "ml_confidence": ml_confidence,
                "domain_overridden": domain_overridden,
            },
            "verdict": resolution.verdict,
            "rationale": resolution.rationale,
            "fixes": resolution.fixes_applied,
            "guidance": resolution.guidance_steps,
            "escalation_summary": resolution.escalation_summary,
            "clarification_questions": resolution.clarification_questions,
            "needs_clarification": resolution.verdict == VERDICT_CLARIFICATION_NEEDED,
            "uncertainty": {
                "entropy": uncertainty_entropy,
                "max_entropy": round(max_entropy, 4),
                "flagged": uncertainty_flagged,
                "top_confidence": round(top_conf, 3),
            },
            "lingual": {
                "urgency": urgency.label,
                "urgency_score": urgency.score,
                "urgency_triggers": urgency.triggers,
                "technical_terms": technical_terms,
                "simplified_summary": lingual.simplified_summary,
                "paraphrased_guidance": lingual.paraphrased_guidance,
                "glossary_used": lingual.glossary_used,
                "locale": lingual.locale,
            },
            "backtracks": backtracks,
            "self_corrections": self_corrections,
            "probe_results": [
                {
                    "probe": p.probe_type,
                    "success": p.success,
                    "output": p.output,
                    "error": p.error,
                }
                for p in probe_results
            ],
            "reflection": {
                "action": reflection.recommended_action if reflection else "continue",
                "top_hypothesis": reflection.top_hypothesis if reflection else None,
                "pivot": reflection.pivot_occurred if reflection else False,
                "stall": reflection.stall_detected if reflection else False,
            },
            "recall": {
                "found": recall.found,
                "records": [
                    {
                        "code": r.code,
                        "title": r.title,
                        "description": r.description,
                        "likely_cause": r.likely_cause,
                        "recommended_action": r.recommended_action,
                        "source_ids": r.source_ids,
                    }
                    for r in recall.records
                ],
                "traceable": recall.traceable,
            },
            "sources_cited": resolution.source_ids,
            "traceability_rate": trace_rate,
            "turn_duration_ms": elapsed_ms,
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _empty_reflection(self) -> ReflectionResult:
        """Reflection placeholder when the act/reflect loop never ran."""
        return ReflectionResult(
            reflection_id=0,
            hypothesis_set=[],
            top_hypothesis=None,
            confidence_changed=False,
            pivot_occurred=False,
            stall_detected=False,
            recommended_action="continue",
            source_ids=[],
        )

    # ------------------------------------------------------------------
    # Agentic helpers (S-021: backtracking, self-correction, uncertainty)
    # ------------------------------------------------------------------
    @staticmethod
    def _pick_next_check(
        plan: DiagnosticPlan,
        next_check_index: int,
        executed_probes: set[str],
        failed_probes: set[str],
        probe_results: List[ProbeResult],
    ) -> Tuple[Optional[DiagnosticCheck], int]:
        """
        Pick the next check to execute from the plan.

        Skips user-guided steps (no T3 probe), probes already executed, and
        probes that already failed — so backtracking tries *alternative*
        checks/hypotheses instead of re-running a dead end. Returns
        (check, next_index) or (None, next_index) when the plan is exhausted.
        """
        while next_check_index < len(plan.checks):
            check = plan.checks[next_check_index]
            next_check_index += 1
            if check.probe_type is None:
                # User-guided visual step — no T3 probe; consider it done
                continue
            probe_id = f"probe_{check.probe_type}"
            if probe_id in executed_probes:
                continue
            if any(
                p.probe_id == probe_id and not p.success for p in probe_results
            ):
                failed_probes.add(check.probe_type)
                continue
            return check, next_check_index
        return None, next_check_index

    @staticmethod
    def _shannon_entropy(probs: Dict[str, float]) -> float:
        """
        Shannon entropy (nats) of a probability distribution.

        Used for entropy-based uncertainty quantification: higher entropy
        means Ken's ML layer is spread across multiple domains, i.e. the
        complaint is ambiguous and Ken should not force a resolution.
        """
        if not probs:
            return 0.0
        return round(
            -sum(p * math.log(p) for p in probs.values() if p > 0.0), 4
        )
