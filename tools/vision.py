"""
Ken - Vision Module
===================
The "vision" module watches Ken's agent loop in real time and emits a
timestamped event stream of every action Ken takes (T1→T2→T3→T4→T6→T5
plus T7 ML and T8 linguistic stages). Designed to feed a live
vector-game visualization so you can watch Ken think, probe, reflect,
recall, and resolve in real time.

This is the renamed successor of tools/live_monitor.py.

Usage:
    from tools.vision import VisionKenAgent
    agent = VisionKenAgent(memory)
    result = agent.diagnose_live(problem, case_id)
    events = result["__live_events__"]   # full action stream
"""

import time
from typing import Any, Dict, List, Optional

from core.agent import KenAgent
from core.config import (
    SKILL_T1, SKILL_T2, SKILL_T3, SKILL_T4, SKILL_T5, SKILL_T6,
    SKILL_V1, SKILL_V2, SKILL_L1,
)
from skills.t1_symptom import Symptom
from skills.t2_planning import DiagnosticCheck, DiagnosticPlan
from skills.t3_execution import ProbeResult
from skills.t4_reflection import ReflectionResult
from skills.t6_recall import RecallResult
from skills.t7_ml import KenML
from skills.t8_lingual import KenLingual
from storage.memory import KenMemory


class VisionKenAgent:
    """
    Wraps KenAgent and emits a live event stream of every action Ken takes.

    Each event is a dict with:
      - t:   monotonic timestamp (seconds since start)
      - skill: "T1".."T8" or "AGENT"
      - action: short description of what Ken did
      - data: structured payload (symptom, plan, probe, reflection, recall, resolution, ml, lingual)
      - confidence: Ken's current confidence (when available)
    """

    def __init__(self, memory: KenMemory):
        self.memory = memory
        self.agent = KenAgent(memory)
        self.events: List[Dict[str, Any]] = []
        self._t0 = time.monotonic()

        # T7 ML layer — fit on the real knowledge base
        from knowledge.kb import KB as kb_store
        self.ml = KenML(memory)
        self.ml.fit(kb_store)

        # T8 linguistic layer
        self.lingual = KenLingual(
            memory,
            domain_keywords=self.agent.t1.DOMAIN_KEYWORDS,
        )

    # ------------------------------------------------------------------
    # Internal event emitter
    # ------------------------------------------------------------------
    def _emit(self, skill: str, action: str, data: Dict[str, Any],
              confidence: Optional[float] = None) -> None:
        self.events.append({
            "t": round(time.monotonic() - self._t0, 3),
            "skill": skill,
            "action": action,
            "data": data,
            "confidence": confidence,
        })

    # ------------------------------------------------------------------
    # Public: run one diagnostic turn, emitting live events
    # ------------------------------------------------------------------
    def diagnose_live(
        self,
        raw_complaint: str,
        case_id: Optional[str] = None,
        domain_hint: Optional[str] = None,
        user_consent_for_destructive: bool = False,
    ) -> Dict[str, Any]:
        """
        Run Ken's full loop on a problem, emitting a live event at each stage.

        Returns the same result dict as KenAgent.diagnose(), plus a
        "__live_events__" key containing the full action stream.
        """
        start = time.monotonic()
        if case_id is None:
            case_id = f"case_{int(start * 1000)}"

        # ---- AGENT: receive problem ----
        self._emit("AGENT", "Received user problem", {
            "complaint": raw_complaint[:200],
            "case_id": case_id,
        })

        # ---- T1: OBSERVE (symptom interpretation) ----
        symptom = self.agent.t1.interpret(raw_complaint)
        if domain_hint:
            symptom.domain = domain_hint
        self._emit("T1", "Interpreted symptom", {
            "domain": symptom.domain,
            "device_type": symptom.device_type,
            "severity": symptom.severity,
            "confidence": symptom.confidence,
            "initial_hypotheses": symptom.initial_hypotheses,
            "source_ids": symptom.source_ids,
        }, confidence=symptom.confidence)

        # Register case in memory
        self.memory.new_case(raw_complaint, symptom.domain, symptom.severity)
        for rec in reversed(self.memory.case_records):
            rec["case_id"] = case_id
            break

        # ---- T7: ML layer (domain classification + KB matching assist) ----
        ml_assist = self._ml_assist(symptom, raw_complaint)
        self._emit("T7", "ML-assisted domain & match scoring", {
            "domain_prediction": ml_assist["domain_prediction"],
            "domain_confidence": ml_assist["domain_confidence"],
            "kb_match_confidence": ml_assist["kb_match_confidence"],
            "features_used": ml_assist["features_used"],
        }, confidence=ml_assist["domain_confidence"])

        # ---- T6: Recall real data ----
        recall = self.agent.t6.recall(symptom.domain, raw_complaint, case_id)
        self._emit("T6", "Recalled real-data records", {
            "found": recall.found,
            "records": [
                {
                    "code": r.code,
                    "title": r.title,
                    "likely_cause": r.likely_cause,
                    "recommended_action": r.recommended_action,
                    "source_ids": r.source_ids,
                } for r in recall.records
            ],
            "traceable": recall.traceable,
        }, confidence=0.9 if recall.found else 0.0)

        # ---- T2: PLAN ----
        plan = self.agent.t2.plan(symptom)
        self._emit("T2", "Generated diagnostic plan", {
            "checks": [
                {
                    "name": c.name,
                    "description": c.description,
                    "cost": c.cost,
                    "probe_type": c.probe_type,
                    "source_ids": c.source_ids,
                } for c in plan.checks
            ],
            "hypothesis_set": plan.hypothesis_set,
            "plan_confidence": plan.plan_confidence,
        }, confidence=plan.plan_confidence)

        # ---- T3/T4: ACT / REFLECT loop (with agentic backtracking) ----
        reflection = None
        probe_results = []
        rounds = 0
        next_check_index = 0
        self.agent.t4._reflection_count = 0  # per-case stall detection

        while rounds < self.agent.MAX_PROBE_ROUNDS:
            rounds += 1

            # Pick next unexecuted check
            check = None
            while next_check_index < len(plan.checks):
                check = plan.checks[next_check_index]
                next_check_index += 1
                if check.probe_type is None:
                    # User-guided visual step — skip T3 probe
                    check = None
                    continue
                if any(
                    p["probe_id"] == f"probe_{check.probe_type}" and not p["success"]
                    for p in probe_results
                ):
                    check = None
                    continue
                break

            if check is None:
                if next_check_index >= len(plan.checks):
                    break  # no more checks -> conclude
                continue

            # ---- T3: ACT ----
            probe_result = self.agent.t3.execute_probe(
                check.probe_type or "adapter_status",
                case_id=case_id,
            )
            probe_results.append({
                "probe_id": f"probe_{probe_result.probe_type}",
                "probe_type": probe_result.probe_type,
                "success": probe_result.success,
                "output": probe_result.output,
                "error": probe_result.error,
                "safe": probe_result.safe,
                "source_ids": probe_result.source_ids,
            })
            self._emit("T3", f"Executed probe: {probe_result.probe_type}", {
                "probe_type": probe_result.probe_type,
                "success": probe_result.success,
                "output": probe_result.output,
                "error": probe_result.error,
                "safe": probe_result.safe,
                "source_ids": probe_result.source_ids,
            }, confidence=0.7 if probe_result.success else 0.3)

            if not probe_result.success:
                self.memory.record_fallback(case_id, "F-04")
                # Agentic backtracking: try next check rather than stalling
                continue

            # ---- T4: REFLECT ----
            plan = self.agent.t4.apply_evidence(plan, probe_result, case_id)
            reflection = self.agent.t4.reflect(plan, symptom, case_id)
            self._emit("T4", "Reflected on evidence", {
                "recommended_action": reflection.recommended_action,
                "top_hypothesis": reflection.top_hypothesis,
                "pivot_occurred": reflection.pivot_occurred,
                "stall_detected": reflection.stall_detected,
                "confidence": reflection.top_hypothesis["confidence"]
                    if reflection.top_hypothesis else 0.0,
                "source_ids": reflection.source_ids,
            }, confidence=reflection.top_hypothesis["confidence"]
               if reflection.top_hypothesis else 0.0)

            if reflection.recommended_action in ("resolve", "escalate"):
                break

        # ---- T5: RESOLVE ----
        resolution = self.agent.t5.resolve(
            symptom, plan,
            reflection or self.agent._empty_reflection(),
            case_id,
            user_consent_for_destructive=user_consent_for_destructive,
            recall_result=recall,
        )
        self._emit("T5", "Resolved case", {
            "verdict": resolution.verdict,
            "rationale": resolution.rationale,
            "fixes_applied": resolution.fixes_applied,
            "guidance_steps": resolution.guidance_steps,
            "escalation_summary": resolution.escalation_summary,
            "source_ids": resolution.source_ids,
        }, confidence={
            "resolved": 0.95, "guided": 0.6, "escalated": 0.3
        }.get(resolution.verdict, 0.5))

        # ---- T8: Linguistic layer (urgency, terms, simplification) ----
        lingual = self._lingual_assist(
            raw_complaint, symptom,
            guidance_steps=resolution.guidance_steps,
        )
        self._emit("T8", "Linguistic analysis (urgency, terms, glossary)", {
            "urgency_score": lingual["urgency_score"],
            "urgency_label": lingual["urgency_label"],
            "urgency_triggers": lingual["urgency_triggers"],
            "technical_terms": lingual["technical_terms"],
            "simplified_summary": lingual["simplified_summary"],
            "paraphrased_guidance": lingual["paraphrased_guidance"],
            "glossary_used": lingual["glossary_used"],
            "locale": lingual["locale"],
        }, confidence=lingual["urgency_score"])

        # ---- RECORD ----
        elapsed_ms = int((time.monotonic() - start) * 1000)
        trace_rate = self.agent.t6.compute_traceability_rate()
        ram_loaded = self.memory.get("ram_loaded_mb") or 0.0
        ram_baseline = self.memory.get("ram_baseline_mb") or 0.0
        self.memory.finalize_case(
            case_id, resolution.verdict, resolution.rationale,
            trace_rate, elapsed_ms, ram_baseline, ram_loaded,
            user_consent_for_destructive=user_consent_for_destructive,
            destructive_action_taken=False,
        )

        result = {
            "case_id": case_id,
            "symptom": {
                "domain": symptom.domain,
                "device_type": symptom.device_type,
                "severity": symptom.severity,
                "confidence": symptom.confidence,
            },
            "verdict": resolution.verdict,
            "rationale": resolution.rationale,
            "fixes": resolution.fixes_applied,
            "guidance": resolution.guidance_steps,
            "escalation_summary": resolution.escalation_summary,
            "probe_results": probe_results,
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
                        "code": r.code, "title": r.title,
                        "description": r.description,
                        "likely_cause": r.likely_cause,
                        "recommended_action": r.recommended_action,
                        "source_ids": r.source_ids,
                    } for r in recall.records
                ],
                "traceable": recall.traceable,
            },
            "ml": ml_assist,
            "lingual": lingual,
            "sources_cited": resolution.source_ids,
            "traceability_rate": trace_rate,
            "turn_duration_ms": elapsed_ms,
            "__live_events__": self.events,
        }
        self.memory.set("diagnostic_turn_median_ms", elapsed_ms)
        return result

    # ------------------------------------------------------------------
    # T7 ML assist (from scratch, no third-party API per C-01)
    # ------------------------------------------------------------------
    def _ml_assist(self, symptom: Symptom, raw_complaint: str) -> Dict[str, Any]:
        """
        ML assist via KenML:
        - Naive Bayes domain prediction
        - TF-IDF cosine similarity ranking of KB records
        - Bloom-filter membership hint
        - MinHash near-duplicate signal
        All pure Python stdlib (no sklearn/torch), per C-01.
        """
        predicted_domain, domain_conf, all_probs = self.ml.classify_domain(
            raw_complaint
        )
        top_kb = self.ml.rank_kb(raw_complaint, top_k=3)
        bloom_hint = self.ml.bloom_hint(raw_complaint.lower())

        return {
            "domain_prediction": predicted_domain,
            "domain_confidence": domain_conf,
            "kb_match_confidence": round(
                top_kb[0][0] if top_kb else 0.0, 3
            ),
            "in_kb_bloom_hint": bloom_hint,
            "top_kb_matches": [
                {"score": round(s, 3), "domain": m["domain"],
                 "code": m["record"].get("code", ""),
                 "title": m["record"].get("title", "")}
                for s, m in top_kb
            ],
            "features_used": {
                "all_domain_log_probs": {
                    c: round(p, 3) for c, p in all_probs.items()
                },
                "kb_records_indexed": len(self.ml._kb_texts),
            },
        }

    # ------------------------------------------------------------------
    # T8 Linguistic assist
    # ------------------------------------------------------------------
    def _lingual_assist(self, raw_complaint: str, symptom: Symptom,
                        guidance_steps: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Linguistic analysis via KenLingual:
        - Urgency/sentiment detection
        - Technical term extraction
        - Simplified summary + paraphrased guidance
        - Cross-lingual glossary (en/es/fr/de), offline (C-06)
        """
        analysis = self.lingual.analyze(
            raw_complaint,
            guidance_steps=guidance_steps or [],
            locale="en",
        )
        return {
            "urgency_score": analysis.urgency.score,
            "urgency_label": analysis.urgency.label,
            "urgency_triggers": analysis.urgency.triggers,
            "technical_terms": analysis.technical_terms,
            "simplified_summary": analysis.simplified_summary,
            "paraphrased_guidance": analysis.paraphrased_guidance,
            "glossary_used": analysis.glossary_used,
            "locale": analysis.locale,
        }
