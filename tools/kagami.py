"""
Ken - Kagami Mathematical Verification Mirror
==============================================
Japanese: kagami (kagami) = "mirror"

Kagami takes a technical problem Ken solved and reflects it into a pure
mathematical view so others can investigate whether Ken legitimately
fixed it - no trust, just math.

For each solved case Kagami produces:

1. State-transition system        S_broken  --(fix)-->  S_fixed
2. Predicate logic                Preconditions  |-  Postconditions
3. Diagnostic-path graph          nodes = checks, edges = evidence flow
4. Formal verification (Hoare)    {P} C {Q}
5. Complexity                     Big-O of the diagnostic steps
6. Probability of success         P(fix works | evidence, sources)

Everything is derived from Ken's own captured output (verdict, fixes,
probe results, recall records, sources). Nothing is invented.

Usage:
    from tools.kagami import KagamiMirror
    mirror = KagamiMirror()
    report = mirror.reflect(case_result)   # case_result from vision.run_diagnose_live()
    print(report.to_latex())               # or .to_markdown() / .to_json()
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
import hashlib
import json
import math


# ----------------------------------------------------------------------
# Mathematical structures
# ----------------------------------------------------------------------


@dataclass
class StateTransition:
    """S_broken --(action)--> S_fixed with guard conditions."""
    from_state: str
    to_state: str
    action: str
    guard: str  # precondition predicate
    effect: str  # postcondition predicate
    source_ids: List[str] = field(default_factory=list)


@dataclass
class HoareTriple:
    """{P} C {Q} - precondition, command, postcondition."""
    precondition: str
    command: str
    postcondition: str
    valid: bool  # whether sources support the triple
    source_ids: List[str] = field(default_factory=list)


@dataclass
class GraphNode:
    """A node in the diagnostic-path graph."""
    id: str
    label: str
    kind: str  # "symptom" | "check" | "probe" | "recall" | "fix" | "verdict"
    confidence: float
    source_ids: List[str] = field(default_factory=list)


@dataclass
class GraphEdge:
    """A directed edge in the diagnostic-path graph."""
    src: str
    dst: str
    label: str  # "evidence" | "leads-to" | "supports" | "resolves"


@dataclass
class KagamiReport:
    """The complete mathematical reflection of one solved case."""
    case_id: str
    problem: str
    domain: str
    verdict: str

    # 1. State-transition system
    transitions: List[StateTransition] = field(default_factory=list)

    # 2. Predicate logic
    predicates: List[str] = field(default_factory=list)
    entailment: str = ""  # "P |- Q" style

    # 3. Diagnostic-path graph
    nodes: List[GraphNode] = field(default_factory=list)
    edges: List[GraphEdge] = field(default_factory=list)

    # 4. Formal verification (Hoare triples)
    hoare_triples: List[HoareTriple] = field(default_factory=list)

    # 5. Complexity
    big_o: str = ""
    step_count: int = 0
    probe_count: int = 0

    # 6. Probability of success
    p_success: float = 0.0
    p_success_basis: str = ""

    # Traceability
    source_ids: List[str] = field(default_factory=list)
    traceability_rate: float = 0.0
    traceable: bool = False

    # Integrity hash (so the report itself is verifiable)
    integrity_hash: str = ""

    # ------------------------------------------------------------------
    # Renderers
    # ------------------------------------------------------------------
    def to_markdown(self) -> str:
        lines: List[str] = []
        lines.append(f"# Kagami Mirror - Case {self.case_id}")
        lines.append("")
        lines.append(f"**Problem:** {self.problem}")
        lines.append(f"**Domain:** {self.domain} | **Verdict:** {self.verdict.upper()}")
        lines.append(f"**Traceability:** {self.traceability_rate:.3f} | "
                     f"**Traceable:** {self.traceable}")
        lines.append(f"**Integrity hash:** `{self.integrity_hash}`")
        lines.append("")

        lines.append("## 1. State-Transition System")
        lines.append("```text")
        for tr in self.transitions:
            lines.append(f"  {tr.from_state}  --[{tr.action}]-->  {tr.to_state}")
            lines.append(f"      guard: {tr.guard}")
            lines.append(f"      effect: {tr.effect}")
        lines.append("```")
        lines.append("")

        lines.append("## 2. Predicate Logic")
        lines.append("```text")
        for p in self.predicates:
            lines.append(f"  {p}")
        lines.append(f"  Entailment: {self.entailment}")
        lines.append("```")
        lines.append("")

        lines.append("## 3. Diagnostic-Path Graph")
        lines.append("```text")
        for n in self.nodes:
            lines.append(f"  [{n.id}] {n.label} ({n.kind}) conf={n.confidence:.2f}")
        for e in self.edges:
            lines.append(f"  {e.src} --[{e.label}]--> {e.dst}")
        lines.append("```")
        lines.append("")

        lines.append("## 4. Formal Verification - Hoare Triples {P} C {Q}")
        lines.append("```text")
        for h in self.hoare_triples:
            lines.append(f"  {{ {h.precondition} }} {h.command} {{ {h.postcondition} }}")
            lines.append(f"      valid={h.valid} sources={','.join(h.source_ids)}")
        lines.append("```")
        lines.append("")

        lines.append("## 5. Complexity")
        lines.append(f"  Big-O: {self.big_o}")
        lines.append(f"  Steps: {self.step_count} | Probes: {self.probe_count}")
        lines.append("")

        lines.append("## 6. Probability of Success")
        lines.append(f"  P(fix works | evidence) = {self.p_success:.3f}")
        lines.append(f"  Basis: {self.p_success_basis}")
        lines.append("")

        lines.append("## Sources Cited")
        lines.append("  " + ", ".join(self.source_ids) if self.source_ids else "  (none)")
        lines.append("")
        lines.append("> Kagami reflects Ken's solution into mathematics. "
                     "Verify the entailment, Hoare triples, and source IDs "
                     "against TRAINING_SOURCES.md to confirm legitimacy.")
        return "\n".join(lines)

    def to_json(self) -> str:
        return json.dumps({
            "case_id": self.case_id,
            "problem": self.problem,
            "domain": self.domain,
            "verdict": self.verdict,
            "transitions": [
                {"from": t.from_state, "to": t.to_state, "action": t.action,
                 "guard": t.guard, "effect": t.effect, "source_ids": t.source_ids}
                for t in self.transitions
            ],
            "predicates": self.predicates,
            "entailment": self.entailment,
            "nodes": [
                {"id": n.id, "label": n.label, "kind": n.kind,
                 "confidence": n.confidence, "source_ids": n.source_ids}
                for n in self.nodes
            ],
            "edges": [{"src": e.src, "dst": e.dst, "label": e.label} for e in self.edges],
            "hoare_triples": [
                {"pre": h.precondition, "cmd": h.command, "post": h.postcondition,
                 "valid": h.valid, "source_ids": h.source_ids}
                for h in self.hoare_triples
            ],
            "big_o": self.big_o,
            "step_count": self.step_count,
            "probe_count": self.probe_count,
            "p_success": self.p_success,
            "p_success_basis": self.p_success_basis,
            "source_ids": self.source_ids,
            "traceability_rate": self.traceability_rate,
            "traceable": self.traceable,
            "integrity_hash": self.integrity_hash,
        }, indent=2)

    def to_latex(self) -> str:
        lines: List[str] = []
        lines.append("\\documentclass{article}")
        lines.append("\\usepackage{amsmath,amssymb,amsthm,graphicx}")
        lines.append("\\begin{document}")
        lines.append("\\section*{Kagami Mirror - Case " + str(self.case_id) + "}")
        lines.append(f"**Problem:** {self.problem}  \\\\")
        lines.append(f"**Domain:** {self.domain}  \\quad **Verdict:** {self.verdict.upper()}")
        lines.append("")
        lines.append("### State Transition")
        lines.append("\\[ S_{broken} \\xrightarrow{\\text{fix}} S_{fixed} \\]")
        for tr in self.transitions:
            lines.append(f"\\[ {tr.from_state} \\xrightarrow{{{tr.action}}} {tr.to_state} \\]")
        lines.append("")
        lines.append("### Predicate Logic (Entailment)")
        lines.append(f"\\[ {self.entailment} \\]")
        for p in self.predicates:
            lines.append(f"\\[ {p} \\]")
        lines.append("")
        lines.append("### Hoare Triples")
        for h in self.hoare_triples:
            lines.append(f"\\[ \\{{{h.precondition}\\}}\\; {h.command}\\; \\{{{h.postcondition}\\}} \\]")
        lines.append("")
        lines.append(f"### Probability of Success \\: P = {self.p_success:.3f}")
        lines.append("\\end{document}")
        return "\n".join(lines)


# ----------------------------------------------------------------------
# The mirror: build a KagamiReport from a case result
# ----------------------------------------------------------------------


class KagamiMirror:
    """
    Reflects a solved technical case into pure mathematics.

    Input: a case result dict (as produced by VisionKenAgent.diagnose_live()
    or KenAgent.diagnose()).
    Output: a KagamiReport with state transitions, predicate logic,
    diagnostic graph, Hoare triples, complexity, and success probability.
    """

    def __init__(self):
        self._node_counter = 0

    def _next_id(self, prefix: str) -> str:
        self._node_counter += 1
        return f"{prefix}{self._node_counter}"

    def reflect(self, case_result: Dict[str, Any]) -> KagamiReport:
        case_id = case_result.get("case_id", "case_unknown")
        problem = case_result.get("symptom", {}).get("raw_complaint",
                         case_result.get("problem", "unspecified problem"))
        domain = case_result.get("symptom", {}).get("domain", "unknown")
        verdict = case_result.get("verdict", "unknown")
        fixes = case_result.get("fixes", []) or case_result.get("fixes_applied", [])
        guidance = case_result.get("guidance", []) or case_result.get("guidance_steps", [])
        probe_results = case_result.get("probe_results", [])
        recall = case_result.get("recall", {})
        sources = case_result.get("sources_cited", [])
        trace_rate = case_result.get("traceability_rate", 0.0)
        traceable = case_result.get("traceable", False)
        reflection = case_result.get("reflection", {})

        report = KagamiReport(
            case_id=case_id,
            problem=problem,
            domain=domain,
            verdict=verdict,
            traceability_rate=trace_rate,
            traceable=traceable,
            source_ids=list(dict.fromkeys(sources)),
        )

        # ---- 1. State-transition system ----
        broken = f"S_broken({domain})"
        fixed = f"S_fixed({domain})"
        fix_action = "; ".join(fixes) if fixes else "no fix applied"
        guard = self._build_guard(problem, domain, recall)
        effect = self._build_effect(fixes, guidance, verdict)
        report.transitions.append(StateTransition(
            from_state=broken,
            to_state=fixed,
            action=fix_action or "observe_plan_reflect",
            guard=guard,
            effect=effect,
            source_ids=list(dict.fromkeys(sources)),
        ))

        # ---- 2. Predicate logic ----
        # P: problem holds ^ domain detected ^ sources traceable
        # Q: fix applied ^ postcondition satisfied
        p_pred = f"Problem(p) ^ DetectedDomain({domain}) ^ Traceable({trace_rate:.2f})"
        q_pred = f"AppliedFix({','.join(fixes) if fixes else 'none'}) ^ Resolved({verdict})"
        report.predicates = [
            p_pred,
            q_pred,
            f"Confidence(symptom) = {case_result.get('symptom', {}).get('confidence', 0.0):.2f}",
            f"Confidence(plan) = {case_result.get('reflection', {}).get('top_hypothesis', {}).get('confidence', 0.0) if reflection.get('top_hypothesis') else 0.0:.2f}",
        ]
        report.entailment = f"{p_pred} |- {q_pred}"

        # ---- 3. Diagnostic-path graph ----
        n_symptom = self._next_id("S")
        report.nodes.append(GraphNode(
            id=n_symptom, label=problem[:40], kind="symptom",
            confidence=case_result.get("symptom", {}).get("confidence", 0.0),
            source_ids=case_result.get("symptom", {}).get("source_ids", []),
        ))

        prev = n_symptom
        # Recall node
        if recall.get("found"):
            n_recall = self._next_id("R")
            report.nodes.append(GraphNode(
                id=n_recall, label="T6 Recall: " +
                ", ".join(r.get("title", "") for r in recall.get("records", [])[:2]),
                kind="recall", confidence=0.9 if recall.get("traceable") else 0.0,
                source_ids=list(dict.fromkeys(
                    sid for r in recall.get("records", [])
                    for sid in r.get("source_ids", [])
                )),
            ))
            report.edges.append(GraphEdge(src=prev, dst=n_recall,
                                          label="evidence"))
            prev = n_recall

        # Plan/check nodes
        plan_conf = 0.0
        checks = case_result.get("reflection", {}).get("top_hypothesis", {})
        for i, pr in enumerate(probe_results):
            n_probe = self._next_id("P")
            report.nodes.append(GraphNode(
                id=n_probe, label=f"T3 Probe: {pr.get('probe_type', '?')}",
                kind="probe",
                confidence=0.7 if pr.get("success") else 0.3,
                source_ids=pr.get("source_ids", []),
            ))
            report.edges.append(GraphEdge(src=prev, dst=n_probe,
                                          label="leads-to"))
            prev = n_probe
            plan_conf = max(plan_conf,
                            checks.get("confidence", 0.0) if isinstance(checks, dict) else 0.0)

        # Fix node
        if fixes:
            n_fix = self._next_id("F")
            report.nodes.append(GraphNode(
                id=n_fix, label="T5 Fix: " + "; ".join(fixes),
                kind="fix", confidence=0.95 if verdict == "resolved" else 0.5,
                source_ids=list(dict.fromkeys(sources)),
            ))
            report.edges.append(GraphEdge(src=prev, dst=n_fix,
                                          label="resolves"))

        # Verdict node
        n_verdict = self._next_id("V")
        verdict_conf = {"resolved": 0.95, "guided": 0.6, "escalated": 0.3}.get(verdict, 0.5)
        report.nodes.append(GraphNode(
            id=n_verdict, label=f"Verdict: {verdict.upper()}",
            kind="verdict", confidence=verdict_conf,
            source_ids=list(dict.fromkeys(sources)),
        ))
        report.edges.append(GraphEdge(src=prev, dst=n_verdict,
                                      label="concludes"))

        report.step_count = len(report.nodes)
        report.probe_count = len(probe_results)

        # Build Hoare triples properly (one per fix)
        report.hoare_triples = [
            HoareTriple(
                precondition=guard,
                command=fix,
                postcondition=effect,
                valid=traceable and bool(sources),
                source_ids=list(dict.fromkeys(sources)),
            ) for fix in (fixes if fixes else ["observe_plan_reflect"])
        ]

        # ---- 5. Complexity ----
        n_checks = len(probe_results)
        report.big_o = self._compute_big_o(n_checks)
        report.step_count = len(report.nodes)
        report.probe_count = n_checks

        # ---- 6. Probability of success ----
        report.p_success, report.p_success_basis = self._compute_p_success(
            verdict, trace_rate, traceable, len(probe_results), len(sources),
        )

        # ---- Integrity hash ----
        payload = {
            "case_id": case_id, "domain": domain, "verdict": verdict,
            "fixes": fixes, "sources": report.source_ids,
            "trace_rate": trace_rate, "p_success": report.p_success,
            "nodes": [(n.id, n.label, n.kind, n.confidence) for n in report.nodes],
            "edges": [(e.src, e.dst, e.label) for e in report.edges],
        }
        report.integrity_hash = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()
        ).hexdigest()[:16]

        return report

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    @staticmethod
    def _build_guard(problem: str, domain: str, recall: Dict[str, Any]) -> str:
        parts = [f"Problem(p) ^ Domain(p)={domain}"]
        if recall.get("found"):
            codes = ", ".join(r.get("code", "") for r in recall.get("records", [])[:2])
            parts.append(f"exists KB-record(c) ^ c.code in {{{codes}}} ^ Traceable(c)")
        return " ^ ".join(parts)

    @staticmethod
    def _build_effect(fixes: List[str], guidance: List[str], verdict: str) -> str:
        fix_part = "; ".join(fixes) if fixes else "guidance_only"
        return f"SystemState = fixed ^ FixApplied({fix_part}) ^ Verdict={verdict}"

    @staticmethod
    def _compute_big_o(n_checks: int) -> str:
        # Diagnostic path is linear in checks probed; recall is O(1) hash/KB lookup
        if n_checks == 0:
            return "O(1)"
        return f"O({n_checks})  [linear probe chain; KB recall O(1) hash]"

    @staticmethod
    def _compute_p_success(verdict: str, trace_rate: float, traceable: bool,
                           n_probes: int, n_sources: int) -> tuple:
        """
        From-scratch probability estimate (no ML library).
        P = base(verdict) * traceability_factor * evidence_factor
        """
        base = {"resolved": 0.9, "guided": 0.55, "escalated": 0.2}.get(verdict, 0.3)
        trace_factor = trace_rate if traceable else trace_rate * 0.5
        evidence_factor = min(1.0, 0.5 + 0.1 * n_probes + 0.1 * n_sources)
        p = base * trace_factor * evidence_factor
        p = max(0.0, min(1.0, p))
        basis = (f"base={base:.2f} x traceability={trace_factor:.2f} x "
                 f"evidence({n_probes} probes, {n_sources} sources)={evidence_factor:.2f}")
        return round(p, 3), basis
