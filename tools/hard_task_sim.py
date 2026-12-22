"""
Ken — Single Hardest Technical Task Simulation
===============================================
Runs Ken's full observe->plan->act->reflect->resolve loop on ONE
genuinely difficult technical problem. Zero clues are given — just a
raw user complaint. Every choice Ken makes is monitored and reported.

Usage:
    python tools/hard_task_sim.py
"""

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.agent import KenAgent
from storage.memory import KenMemory


# ---------------------------------------------------------------------------
# THE HARDEST TASK — one raw user complaint, zero clues, no hints.
# ---------------------------------------------------------------------------
HARD_PROBLEM = (
    "My laptop is completely dead. It won't turn on at all - no lights, "
    "no fan noise, no screen, nothing happens when I press the power button. "
    "It was working perfectly this morning. I already tried plugging it into "
    "a different wall outlet and it still doesn't work. When I plug in the "
    "charger, the charger's indicator light doesn't turn on. I unplugged "
    "everything (USB drives, mouse) and held the power button for 30 seconds "
    "but it's still dead."
)

CASE_ID = "hard_task_001"


def run_hard_task() -> dict:
    """Run Ken on the single hardest task and capture everything."""
    memory = KenMemory()
    agent = KenAgent(memory)

    start = time.monotonic()
    result = agent.diagnose(HARD_PROBLEM, case_id=CASE_ID)
    elapsed_ms = int((time.monotonic() - start) * 1000)

    return {
        "problem": HARD_PROBLEM,
        "case_id": CASE_ID,
        "elapsed_ms": elapsed_ms,
        "ken_output": result,
        "memory_counters": dict(memory.counters),
        "case_record": next(
            (r for r in memory.case_records if r["case_id"] == CASE_ID), {}
        ),
    }


def print_report(report: dict) -> None:
    """Print a clear, complete report of everything Ken did."""
    out = report["ken_output"]
    cr = report["case_record"]

    print("=" * 80)
    print("KEN — SINGLE HARDEST TECHNICAL TASK — FULL MONITORING REPORT")
    print("=" * 80)
    print()

    # --- The problem given to Ken (no clues) ---
    print("PROBLEM GIVEN TO KEN (zero clues):")
    print("-" * 80)
    print(report["problem"])
    print()

    # --- T1: Symptom interpretation ---
    s = out["symptom"]
    print("T1 — SYMPTOM INTERPRETATION (Ken's understanding of the problem):")
    print("-" * 80)
    print(f"  Domain detected:    {s['domain']}")
    print(f"  Device type:        {s['device_type']}")
    print(f"  Severity:           {s['severity']}")
    print(f"  Confidence:         {s['confidence']}")
    print()

    # --- T2: Diagnostic plan ---
    print("T2 — DIAGNOSTIC PLAN (checks Ken decided to run):")
    print("-" * 80)
    # We don't have direct plan access in the result, but probe_results
    # and reflection show what happened. We'll note it from probe results.
    print(f"  Total probes executed: {len(out['probe_results'])}")
    print()

    # --- T3: Probes executed ---
    print("T3 — LOCAL EXECUTION / PROBES (what Ken actually ran):")
    print("-" * 80)
    if out["probe_results"]:
        for p in out["probe_results"]:
            status = "OK" if p["success"] else "FAILED"
            print(f"  Probe: {p['probe']}")
            print(f"    Result: {status}")
            print(f"    Output: {p['output'] or '(none)'}")
            if p["error"]:
                print(f"    Error: {p['error']}")
            print()
    else:
        print("  (No T3 probes executed — all checks were user-guided visual steps)")
        print()

    # --- T4: Reflection ---
    r = out["reflection"]
    print("T4 — EVIDENCE REASONING / REFLECTION (Ken's reasoning):")
    print("-" * 80)
    print(f"  Recommended action: {r['action']}")
    print(f"  Top hypothesis:     {r['top_hypothesis']}")
    print(f"  Pivot occurred:     {r['pivot']}")
    print(f"  Stall detected:     {r['stall']}")
    print()

    # --- T6: Recall ---
    rc = out["recall"]
    print("T6 — REAL-DATA RECALL (what Ken found in his knowledge base):")
    print("-" * 80)
    print(f"  Record found: {rc['found']}")
    print(f"  Traceable:    {rc['traceable']}")
    if rc["records"]:
        for rec in rc["records"]:
            print(f"    Record: {rec['code']} — {rec['title']}")
            print(f"      Likely cause: {rec['likely_cause']}")
            print(f"      Recommended action: {rec['recommended_action']}")
            print(f"      Source IDs: {rec['source_ids']}")
    else:
        print("    (No matching real-data record found)")
    print()

    # --- T5: Resolution ---
    print("T5 — RESOLUTION (Ken's final decision and fix):")
    print("-" * 80)
    print(f"  Verdict:   {out['verdict'].upper()}")
    print(f"  Rationale: {out['rationale']}")
    if out["fixes"]:
        print("  Fix applied:")
        for f in out["fixes"]:
            print(f"    - {f}")
    if out["guidance"]:
        print("  Guidance steps:")
        for g in out["guidance"]:
            print(f"    - {g}")
    if out["escalation_summary"]:
        print(f"  Escalation summary: {out['escalation_summary']}")
    print(f"  Sources cited: {out['sources_cited']}")
    print()

    # --- Counters ---
    print("KEN MEMORY COUNTERS (this task):")
    print("-" * 80)
    for k in [
        "symptoms_interpreted", "plans_generated", "probes_run",
        "probes_safe", "probes_blocked", "probe_failures",
        "reflections_per_case", "confidence_updates",
        "hypothesis_pivots", "reflection_stalls",
        "resolutions_applied", "resolutions_guided",
        "escalations_issued", "recalls_performed",
        "source_misses", "traceability_rate",
    ]:
        print(f"  {k:>32}: {report['memory_counters'].get(k)}")
    print()

    # --- Timing ---
    print(f"Total turn time: {report['elapsed_ms']} ms")
    print(f"Traceability rate: {out['traceability_rate']}")
    print()

    print("=" * 80)
    print("END OF MONITORING REPORT")
    print("=" * 80)

    # Save JSON
    out_path = Path("hard_task_report.json")
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nDetailed JSON report saved to: {out_path.resolve()}")


def main() -> None:
    print("Running Ken on the single hardest technical task...\n")
    report = run_hard_task()
    print_report(report)


if __name__ == "__main__":
    main()
