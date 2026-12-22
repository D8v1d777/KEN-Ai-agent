"""
Ken — Live Demo Runner
======================
Runs Ken's LiveKenAgent on a real junior-dev-class hardware problem with
zero clues, captures every T1→T2→T3→T4→T6→T5 action as a timestamped
event stream, and saves it to JSON for the vector-game visualization.

Problem sourced from Tom's Hardware forums (junior-dev hardware troubleshooting):
  "PC getting stuck in boot loops on startup + loud buzzing in headphones
   and microphone"

Run:  python tools/run_live_demo.py
"""

import json
import sys
from pathlib import Path

# Ensure the ken package is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from storage.memory import KenMemory
from tools.vision import VisionKenAgent


REAL_PROBLEM = (
    "PC getting stuck in boot loops on startup + loud buzzing in "
    "headphones and microphone"
)


def main() -> None:
    memory = KenMemory("MEMORY.md")
    agent = VisionKenAgent(memory)

    print("=" * 60)
    print("KEN LIVE — Zero-Clue Diagnostic Run")
    print("=" * 60)
    print(f"\nProblem: {REAL_PROBLEM}\n")
    print("Ken's agent loop: T1 -> T2 -> T3 -> T4 -> T6 -> T5\n")
    print("-" * 60)

    result = agent.diagnose_live(
        raw_complaint=REAL_PROBLEM,
        case_id="case_tomshardware_bootloop_001",
        domain_hint=None,  # zero clues — let Ken detect the domain
        user_consent_for_destructive=False,
    )

    # Print the live event stream as it happened
    for i, ev in enumerate(result["__live_events__"], 1):
        conf = f" (confidence: {ev['confidence']:.2f})" if ev["confidence"] is not None else ""
        print(f"\n[{i:02d}] t={ev['t']:6.3f}s  {ev['skill']}: {ev['action']}{conf}")
        data = ev["data"]
        if ev["skill"] == "T1":
            print(f"         Domain: {data['domain']} | Device: {data['device_type']} | "
                  f"Severity: {data['severity']}")
            print(f"         Hypotheses: {', '.join(data['initial_hypotheses'][:3])}")
        elif ev["skill"] == "T6":
            print(f"         Records found: {data['found']} | Traceable: {data['traceable']}")
            for r in data["records"][:3]:
                print(f"         - [{r['code']}] {r['title']} -> {r['recommended_action'][:70]}")
        elif ev["skill"] == "T2":
            print(f"         Plan: {len(data['checks'])} checks | "
                  f"Plan confidence: {data['plan_confidence']:.2f}")
            for c in data["checks"][:3]:
                print(f"         - {c['name']} ({c['probe_type']})")
        elif ev["skill"] == "T3":
            print(f"         Probe: {data['probe_type']} -> "
                  f"{'SUCCESS' if data['success'] else 'FAILED'}")
            if data["output"]:
                print(f"         Output: {data['output'][:80]}")
        elif ev["skill"] == "T4":
            print(f"         Action: {data['recommended_action']} | "
                  f"Hypothesis: {data['top_hypothesis']}")
        elif ev["skill"] == "T5":
            print(f"         Verdict: {data['verdict']}")
            print(f"         Rationale: {data['rationale']}")
            if data["fixes_applied"]:
                print(f"         Fixes applied: {', '.join(data['fixes_applied'])}")
        elif ev["skill"] == "AGENT":
            print(f"         Case: {data['case_id']}")

    print("\n" + "=" * 60)
    print("RESULT")
    print("=" * 60)
    print(f"Case ID:       {result['case_id']}")
    print(f"Verdict:       {result['verdict'].upper()}")
    print(f"Domain:        {result['symptom']['domain']}")
    print(f"Device:        {result['symptom']['device_type']}")
    print(f"Severity:      {result['symptom']['severity']}")
    print(f"Traceability:  {result['traceability_rate']:.3f}")
    print(f"Duration:      {result['turn_duration_ms']} ms")
    print(f"Rationale:     {result['rationale']}")
    if result["fixes"]:
        print(f"Fixes applied: {', '.join(result['fixes'])}")
    if result["guidance"]:
        print(f"Guidance:      {'; '.join(result['guidance'])}")
    print(f"Sources cited: {', '.join(result['sources_cited'])}")
    print("=" * 60)

    # Save full result + event stream for the vector game
    out_path = Path(__file__).resolve().parent / "ken_live_events.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(f"\nLive events + full result saved to: {out_path}")

    # Also save memory state
    memory.save()
    print(f"Memory state saved to: MEMORY.md")


if __name__ == "__main__":
    main()
