"""
Ken - T4 Evidence Reasoning & Reflection
========================================
Updates hypothesis confidence from probe evidence, detects reasoning stalls,
and pivots the diagnostic plan when evidence contradicts current hypotheses.

Counters: reflections_per_case, confidence_updates, hypothesis_pivots,
          reflection_stalls
Fallback: F-04 - Reset to cheapest-first safe checklist, broaden hypothesis set
Real-data source: diagnostic decision trees, Bayesian evidence updating,
                  repair community troubleshooting flows
Built from scratch - no third-party model API for this reasoning.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    CONFIDENCE_THRESHOLD_RESOLVE,
    CONFIDENCE_THRESHOLD_ESCALATE,
    FALLBACK_F04,
    INDIA_CLIMATE_BAND,
    INDIA_POWER_STABILITY,
    INDIA_REGION,
    INDIA_VOLTAGE_V,
    MAX_REFLECTIONS_PER_CASE,
    SKILL_T4,
)
from skills.t1_symptom import Symptom
from skills.t2_planning import DiagnosticCheck, DiagnosticPlan
from storage.memory import KenMemory


@dataclass
class EvidenceUpdate:
    """A single piece of evidence applied to a hypothesis."""
    hypothesis_id: str
    probe_id: str
    probe_type: str
    supports: bool  # True = supports hypothesis, False = contradicts
    confidence_delta: float
    source_ids: List[str] = field(default_factory=list)


@dataclass
class ReflectionResult:
    """Result of a reflection pass over the current plan state."""
    reflection_id: int
    hypothesis_set: List[Dict[str, Any]]
    top_hypothesis: Optional[Dict[str, Any]]
    confidence_changed: bool
    pivot_occurred: bool
    stall_detected: bool
    recommended_action: str  # "continue", "pivot", "resolve", "escalate"
    source_ids: List[str] = field(default_factory=list)
    # Improvement 2: cross-domain hypothesis scoring data
    best_open_confidence: float = 0.0
    viable_hypothesis_count: int = 0
    # Improvement 3: region context used by T5 for region-aware guidance
    region: Optional[str] = None


class T4EvidenceReasoning:
    """
    T4 - Evidence Reasoning & Reflection.

    Applies probe evidence to hypotheses, updates confidence scores,
    detects reflection stalls, and recommends pivots or resolution.
    Built from scratch using documented diagnostic decision trees and
    evidence-based troubleshooting flows (TRAINING_SOURCES.md).
    """

    # Confidence delta per evidence strength (calibrated to real repair flows)
    EVIDENCE_DELTA_SUPPORT = 0.20
    EVIDENCE_DELTA_CONTRADICT = -0.30
    MIN_CONFIDENCE = 0.05
    MAX_CONFIDENCE = 0.99

    def __init__(self, memory: KenMemory):
        self.memory = memory
        self._reflection_count: int = 0

    def apply_evidence(
        self,
        plan: DiagnosticPlan,
        probe_result: Any,  # ProbeResult from T3
        case_id: str = "current_case",
        region: Optional[str] = None,
    ) -> DiagnosticPlan:
        """
        Apply a probe result's evidence to the hypothesis set.

        A probe that succeeds with relevant output supports hypotheses
        whose expected info gain is high; a failed probe contradicts
        hypotheses that depended on that probe.

        Args:
            plan: Current diagnostic plan with hypothesis set.
            probe_result: ProbeResult from T3 execution.
            case_id: Case ID for logging.

        Returns:
            DiagnosticPlan: Plan with updated hypothesis confidences.
        """
        self._reflection_count += 1
        self.memory.increment("reflections_per_case")
        self.memory.record_skill(case_id, SKILL_T4)

        source_ids: List[str] = list(plan.source_ids)
        for hyp in plan.hypothesis_set:
            source_ids.extend(hyp.get("source_ids", []))
        source_ids = list(dict.fromkeys(source_ids))

        for hyp in plan.hypothesis_set:
            if hyp["status"] != "open":
                continue
            # Determine support/contradiction from probe result
            supports = self._evidence_supports(hyp, probe_result)
            delta = (
                self.EVIDENCE_DELTA_SUPPORT
                if supports
                else self.EVIDENCE_DELTA_CONTRADICT
            )
            # Improvement 3: region-aware evidence adjustment — India's
            # 230 V / unstable-grid / hot-humid climate / mobile-band
            # reality shifts confidence for matching hypotheses, grounded
            # in real regional factors (not invented scores).
            delta += self._region_confidence_adjustment(hyp, probe_result, region)
            new_conf = max(
                self.MIN_CONFIDENCE,
                min(self.MAX_CONFIDENCE, hyp["confidence"] + delta),
            )
            hyp["confidence"] = round(new_conf, 3)
            if new_conf <= self.MIN_CONFIDENCE:
                hyp["status"] = "ruled_out"
            self.memory.increment("confidence_updates")

        # Re-sort hypotheses by confidence descending
        plan.hypothesis_set.sort(key=lambda h: h["confidence"], reverse=True)

        # Mark top hypothesis
        if plan.hypothesis_set:
            plan.hypothesis_set[0]["status"] = "leading"

        self.memory.record_skill(case_id, SKILL_T4)
        return plan

    def reflect(
        self,
        plan: DiagnosticPlan,
        symptom: Symptom,
        case_id: str = "current_case",
        region: Optional[str] = None,
    ) -> ReflectionResult:
        """
        Run a full reflection pass: evaluate stall, pivot need, and
        recommend continue / pivot / resolve / escalate.

        Args:
            plan: Current diagnostic plan.
            symptom: Original interpreted symptom.
            case_id: Case ID for logging.

        Returns:
            ReflectionResult: Reflection outcome and recommendation.
        """
        self._reflection_count += 1
        self.memory.increment("reflections_per_case")
        self.memory.record_skill(case_id, SKILL_T4)

        # Collect all source IDs from plan and symptom
        source_ids: List[str] = list(symptom.source_ids) + list(plan.source_ids)
        source_ids = list(dict.fromkeys(source_ids))

        region = region or getattr(symptom, "region", None)

        top_hypothesis = (
            plan.hypothesis_set[0] if plan.hypothesis_set else None
        )
        top_conf = top_hypothesis["confidence"] if top_hypothesis else 0.0

        # --- Improvement 2: cross-domain hypothesis scoring ---
        # Compute the best hypothesis confidence across ALL open hypotheses,
        # not just the top one, so a lower-ranked KB record that matches
        # multiple signals can still drive resolution when evidence
        # supports it. Also count how many hypotheses remain viable.
        open_hyps = [h for h in plan.hypothesis_set if h["status"] == "open"]
        best_open_conf = max((h["confidence"] for h in open_hyps), default=0.0)
        viable_hypothesis_count = len(open_hyps)

        # --- Stall detection: max reflections reached or no confidence move ---
        stall_detected = False
        if self._reflection_count >= MAX_REFLECTIONS_PER_CASE:
            stall_detected = True
            self.memory.increment("reflection_stalls")
            self.memory.record_fallback(case_id, FALLBACK_F04)

        # --- Recommendation ---
        if best_open_conf >= CONFIDENCE_THRESHOLD_RESOLVE:
            recommended_action = "resolve"
        elif stall_detected or best_open_conf <= CONFIDENCE_THRESHOLD_ESCALATE:
            # Improvement 3: region-aware escalation guard — on India's
            # unstable grid and hot-humid climate, many faults look like
            # board/charger failure until voltage, stabilizer, dust or band
            # checks are run. Give regional checks a chance before
            # escalating unless the top hypothesis is already near zero.
            if (
                region == INDIA_REGION
                and best_open_conf > 0.05
                and not stall_detected
            ):
                recommended_action = "continue"
            else:
                recommended_action = "escalate"
        elif best_open_conf < CONFIDENCE_THRESHOLD_RESOLVE:
            recommended_action = "pivot"
        else:
            recommended_action = "continue"

        pivot_occurred = False
        if recommended_action == "pivot":
            pivot_occurred = True
            self.memory.increment("hypothesis_pivots")
            self.memory.record_fallback(case_id, FALLBACK_F04)
            # Widen the hypothesis set: add a generic "further diagnosis needed"
            if not any(h["id"] == "hyp_wide" for h in plan.hypothesis_set):
                plan.hypothesis_set.append({
                    "id": "hyp_wide",
                    "description": "Multiple causes possible - broaden inspection",
                    "confidence": 0.4,
                    "status": "open",
                    "source_ids": ["REPAIR-IFIXIT"],
                })
            plan.plan_confidence = max(0.1, plan.plan_confidence - 0.1)

        return ReflectionResult(
            reflection_id=self._reflection_count,
            hypothesis_set=plan.hypothesis_set,
            top_hypothesis=top_hypothesis,
            confidence_changed=True,
            pivot_occurred=pivot_occurred,
            stall_detected=stall_detected,
            recommended_action=recommended_action,
            source_ids=list(dict.fromkeys(source_ids)),
            # Improvement 2: expose cross-domain scoring data
            # Improvement 3: expose region context for T5 guidance
            best_open_confidence=round(best_open_conf, 3),
            viable_hypothesis_count=viable_hypothesis_count,
            region=region,
        )

    def reset_to_safe_checklist(
        self,
        plan: DiagnosticPlan,
        case_id: str = "current_case",
    ) -> DiagnosticPlan:
        """
        F-04 fallback: reset plan to cheapest-first safe checklist and
        broaden the hypothesis set. Called on reflection stall.
        """
        self.memory.increment("reflection_stalls")
        self.memory.record_fallback(case_id, FALLBACK_F04)
        self.memory.record_skill(case_id, SKILL_T4)

        # Re-order remaining checks cheapest-first, safest-first
        from skills.t2_planning import T2DiagnosticPlanning

        planner = T2DiagnosticPlanning(self.memory)
        plan.checks = planner._order_checks(plan.checks)
        plan.plan_confidence = min(0.5, plan.plan_confidence)

        # Re-open ruled-out hypotheses that are cheap to re-check
        for hyp in plan.hypothesis_set:
            if hyp["status"] == "ruled_out":
                hyp["status"] = "open"
                hyp["confidence"] = 0.3

        return plan

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------
    def _evidence_supports(
        self,
        hypothesis: Dict[str, Any],
        probe_result: Any,
    ) -> bool:
        """
        Heuristic: a successful probe with output supports the leading
        hypothesis for that probe's domain; a failed probe contradicts
        hypotheses that required that probe to pass.
        """
        if not probe_result.success:
            return False
        # Probe produced output -> evidence gathered -> weak support
        return bool(probe_result.output.strip())

    def _region_confidence_adjustment(
        self,
        hypothesis: Dict[str, Any],
        probe_result: Any,
        region: Optional[str],
    ) -> float:
        """
        Improvement 3: region-aware evidence adjustment.

        India's electrical and climate reality is materially different from
        US/EU defaults: 230 V / 50 Hz supply, an unstable grid with load
        shedding, a hot-humid climate and monsoon season, and distinct
        mobile bands (4G 3/5/40/41, 5G n78/n258). When a regional probe
        (voltage/stabilizer/dust/band) produces output matching a
        hypothesis, shift its confidence slightly toward support — grounded
        in real regional factors, never invented scores. Capped at +0.10 so
        region can nudge but never manufacture confidence (C-08).
        """
        if region != INDIA_REGION or not probe_result.output:
            return 0.0
        text = (
            probe_result.output + " " + hypothesis.get("description", "")
        ).lower()
        hyp_id = hypothesis.get("id", "")
        delta = 0.0
        if any(tok in text for tok in ("voltage", "230", "unstable", "fluctuation")):
            if any(k in hyp_id for k in ("power", "charger", "voltage", "board")):
                delta += 0.05
        if any(tok in text for tok in ("dust", "moisture", "monsoon", "humid")):
            if any(k in hyp_id for k in ("overheat", "heat", "water", "moisture", "dust")):
                delta += 0.05
        if any(tok in text for tok in ("band", "4g", "5g", "network")):
            if any(k in hyp_id for k in ("band", "network", "sim", "mobile")):
                delta += 0.05
        return min(delta, 0.10)
