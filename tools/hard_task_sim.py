"""
Ken — Hardest Technical Task Simulation
=========================================
Runs Ken's full observe->plan->act->reflect->resolve loop on ONE OR MORE
genuinely difficult technical problems. Zero clues are given — just a raw
user complaint. Every choice Ken makes is monitored and reported.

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
# THE HARDEST TASKS — multi-domain, intermittent, zero-clue technical
# problems. Ken is given only a raw complaint with no hints. These are
# designed to stretch Ken beyond his knowledge base: if he has no matching
# real-data record he must escalate or ask clarification honestly (C-08)
# rather than forcing a wrong guess.
# ---------------------------------------------------------------------------
HARD_PROBLEMS = [
    {
        "case_id": "hard_multi_001",
        "name": "Cross-domain phone + audio + display, intermittent",
        "problem": (
            "My phone charges only when I wiggle the cable, and now there's a "
            "buzzing in the earpiece during calls and the screen flickers when "
            "I plug in headphones. It started after I dropped it. No error "
            "codes, no crash, no water damage."
        ),
    },
    {
        "case_id": "hard_multi_002",
        "name": "Multi-domain laptop, intermittent, no code",
        "problem": (
            "My laptop turns on and the fans spin loudly, but the screen stays "
            "black, the keyboard backlight won't turn on, and it won't charge. "
            "An external monitor works fine. It happens more when the laptop is "
            "warm. No beep codes, no error message."
        ),
    },
    {
        "case_id": "hard_multi_003",
        "name": "Wi-Fi + IoT + networking, intermittent at night",
        "problem": (
            "My smart lights and camera keep dropping off Wi-Fi every night "
            "around midnight, my phone can't cast to the TV anymore, and the "
            "router admin page loads very slowly. Rebooting the router helps "
            "for a few hours. No error lights on the router."
        ),
    },
    {
        "case_id": "hard_multi_004",
        "name": "Audio + laptop, intermittent after update, no code",
        "problem": (
            "A buzzing sound comes from my laptop speakers that changes pitch "
            "when I move the mouse, and my headphones only crackle on the left "
            "side. It started after a Windows update. No error message, no "
            "device missing in Device Manager."
        ),
    },
    {
        "case_id": "hard_multi_005",
        "name": "TV + Wi-Fi + power, intermittent, self-turns-on",
        "problem": (
            "My TV turns itself on at 3 AM, the standby light blinks in an "
            "uneven pattern, and it drops Wi-Fi whenever it's turned on. "
            "Unplugging it for a full day fixes it temporarily, then it comes "
            "back. No error code on screen."
        ),
    },
    {
        "case_id": "hard_multi_006",
        "name": "Phone dead, zero clues, no match",
        "problem": (
            "My phone won't turn on at all. No charging light, no vibration, "
            "no response to holding power and volume down together. I tried "
            "three different chargers and cables. No water damage, no drops, "
            "no error of any kind."
        ),
    },
    {
        "case_id": "hard_multi_007",
        "name": "Gaming console won't turn on, pulsing blue light",
        "problem": (
            "My game console won't turn on at all. The power light pulses blue "
            "then turns off, there's no picture on the TV, and the controller "
            "won't connect. I tried a different power cable and HDMI port. "
            "No error code on screen, no beep, no water damage."
        ),
    },
    {
        "case_id": "hard_multi_008",
        "name": "Smart home Matter hub won't pair any devices",
        "problem": (
            "My smart home hub stopped pairing any new Zigbee or Matter "
            "devices. My existing smart bulbs still work but nothing new will "
            "join. The hub's admin page loads fine and it's online. I reset "
            "one bulb but it still won't pair. No error lights on the hub."
        ),
    },
    {
        "case_id": "hard_multi_009",
        "name": "Tablet won't charge, screen flickers, cross-domain",
        "problem": (
            "My tablet won't charge no matter what cable I use, the screen "
            "flickers green when I plug it in, and it won't turn on anymore. "
            "It was working fine yesterday. No drops, no water, no error "
            "message. Tried two different chargers and cables."
        ),
    },
    {
        "case_id": "hard_multi_010",
        "name": "VR headset dead, won't charge or pair",
        "problem": (
            "My VR headset won't turn on. The display stays black, the "
            "controllers won't pair, and there's no light on the headset "
            "when I press the power button. I tried charging it for hours "
            "with different cables. No error message, no overheating, no "
            "drops or impacts."
        ),
    },
    {
        "case_id": "hard_multi_011",
        "name": "Drone won't take off, gimbal and compass errors",
        "problem": (
            "My drone won't take off. The propellers spin but there's no "
            "lift, the gimbal gives an overload error, and the app reports "
            "a compass error. It won't hover in place. No crash, no water "
            "damage, no error lights beyond the gimbal warning."
        ),
    },
    {
        "case_id": "hard_multi_012",
        "name": "NAS won't boot, degraded volume, shares inaccessible",
        "problem": (
            "My NAS won't boot after a power outage. The storage volume is "
            "degraded, I can't access my network shares, and the admin "
            "page won't load. The drives spin up but the system stays "
            "offline. No beep codes, no display output."
        ),
    },
    {
        "case_id": "hard_multi_013",
        "name": "Car infotainment dead touchscreen, Bluetooth, camera",
        "problem": (
            "My car's infotainment touchscreen won't respond to touch, "
            "Bluetooth won't pair my phone, and the backup camera shows a "
            "black screen. It started after the car battery was "
            "disconnected. No error codes on the display."
        ),
    },
    {
        "case_id": "hard_multi_014",
        "name": "Gaming console stuck in safe mode loop after outage",
        "problem": (
            "My game console won't start normally. It boots into a "
            "'Safe Mode' screen every time and won't go past it, and "
            "restarting just brings back the same Safe Mode screen. It "
            "started after a power outage while the console was on. No "
            "error code on screen, no disc stuck inside."
        ),
    },
    {
        "case_id": "hard_multi_015",
        "name": "Nintendo Switch won't charge after long storage",
        "problem": (
            "My Nintendo Switch won't turn on and shows no charging "
            "light when plugged in. It was stored in a drawer for months "
            "and worked fine before that. I tried the charger that came "
            "with it and a phone charger, both nothing. No drops, no "
            "water damage."
        ),
    },
    {
        "case_id": "hard_multi_016",
        "name": "Xbox One dead, power brick orange light",
        "problem": (
            "My Xbox One won't turn on at all. The power supply brick "
            "has an orange light and pressing the console power button "
            "does nothing. I tried a different wall outlet and the same "
            "thing happens. No lights on the console, no sound."
        ),
    },
    {
        "case_id": "hard_multi_017",
        "name": "Multi-device power surge: phone, watch, earbuds all dead",
        "problem": (
            "After last night's thunderstorm, my phone, smartwatch, and "
            "wireless earbuds all stopped charging. Each device works "
            "fine if it already has battery, but none of them take a "
            "charge now with any of my cables. The wall outlets work for "
            "other things. No water damage, no drops."
        ),
    },
    {
        "case_id": "hard_multi_018",
        "name": "Laptop only boots in safe mode, blue screen, won't shut down",
        "problem": (
            "My laptop only starts in Safe Mode. A normal boot shows a "
            "blue screen and restarts, and when I try to shut down it "
            "just freezes. It started after an update was interrupted. "
            "No error code stays on screen long enough to read."
        ),
    },
    {
        "case_id": "hard_multi_019",
        "name": "Smart TV app crash loop and Wi-Fi failure",
        "problem": (
            "My smart TV apps crash seconds after opening, and the TV "
            "won't stay connected to Wi-Fi even though my phone works "
            "fine on the same network. Restarting the TV helps for a few "
            "minutes, then the apps crash again. No error code."
        ),
    },
    {
        "case_id": "hard_multi_020",
        "name": "Out of domain: e-bike battery and display dead after rain",
        "problem": (
            "My electric bike's battery won't charge and the display is "
            "dead after I rode it in heavy rain. The motor won't engage "
            "and there are no error codes on the display. It worked fine "
            "before the rain. No crashes or impacts."
        ),
    },
]


def run_hard_task(problem: dict) -> dict:
    """Run Ken on one hard task and capture everything."""
    memory = KenMemory()
    agent = KenAgent(memory)

    start = time.monotonic()
    result = agent.diagnose(
        problem["problem"],
        case_id=problem["case_id"],
    )
    elapsed_ms = int((time.monotonic() - start) * 1000)

    return {
        "problem": problem,
        "case_id": problem["case_id"],
        "elapsed_ms": elapsed_ms,
        "ken_output": result,
        "memory_counters": dict(memory.counters),
        "case_record": next(
            (r for r in memory.case_records if r["case_id"] == problem["case_id"]),
            {},
        ),
    }


def print_report(report: dict) -> None:
    """Print a clear, complete report of everything Ken did on one task."""
    p = report["problem"]
    out = report["ken_output"]
    cr = report["case_record"]

    print("=" * 80)
    print(f"KEN HARD TASK — {p['name']} [{p['case_id']}]")
    print("=" * 80)
    print()

    print("PROBLEM GIVEN TO KEN (zero clues):")
    print("-" * 80)
    print(p["problem"])
    print()

    # --- T1: Symptom interpretation ---
    s = out["symptom"]
    print("T1 — SYMPTOM INTERPRETATION (Ken's understanding of the problem):")
    print("-" * 80)
    print(f"  Domain detected:    {s['domain']}")
    print(f"  Device type:        {s['device_type']}")
    print(f"  Severity:           {s['severity']}")
    print(f"  Confidence:         {s['confidence']}")
    print(f"  ML domain:          {s['ml_domain']} (conf {s['ml_confidence']})")
    print(f"  Domain overridden:  {s['domain_overridden']}")
    print()

    # --- T3: Probes executed ---
    print("T3 — LOCAL EXECUTION / PROBES (what Ken actually ran):")
    print("-" * 80)
    if out["probe_results"]:
        for p_ in out["probe_results"]:
            status = "OK" if p_["success"] else "FAILED"
            print(f"  Probe: {p_['probe']} -> {status}")
            if p_["output"]:
                print(f"    Output: {p_['output']}")
            if p_["error"]:
                print(f"    Error: {p_['error']}")
    else:
        print("  (No T3 probes executed)")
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
        print("    (No matching real-data record found — Ken must not guess)")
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
        print(f"  Escalation summary:\n{out['escalation_summary']}")
    print(f"  Sources cited: {out['sources_cited']}")
    if out["needs_clarification"]:
        print("  Clarification questions:")
        for q in out["clarification_questions"]:
            print(f"    - {q}")
    print()

    # --- Agentic behavior ---
    print("AGENTIC BEHAVIOR:")
    print("-" * 80)
    print(f"  Backtracks:       {out['backtracks']}")
    print(f"  Self-corrections: {out['self_corrections']}")
    print(f"  Uncertainty flag: {out['uncertainty']['flagged']} "
          f"(entropy {out['uncertainty']['entropy']}, "
          f"top_conf {out['uncertainty']['top_confidence']})")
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

    print(f"Total turn time: {report['elapsed_ms']} ms")
    print(f"Traceability rate: {out['traceability_rate']}")
    print()
    print("=" * 80)
    print("END OF MONITORING REPORT")
    print("=" * 80)
    print()


def main() -> None:
    print(f"Running Ken on {len(HARD_PROBLEMS)} hardest technical tasks...\n")
    reports = []
    for problem in HARD_PROBLEMS:
        report = run_hard_task(problem)
        reports.append(report)
        print_report(report)

    # ---- Aggregate summary ----
    print("=" * 80)
    print("AGGREGATE SUMMARY — HARD TASKS")
    print("=" * 80)
    print(f"{'Case ID':<18} {'Verdict':<14} {'Domain':<10} {'Conf':>6} {'Trace':>6} {'Time(ms)':>8}  Problem")
    print("-" * 100)
    for rep in reports:
        o = rep["ken_output"]
        print(
            f"{rep['case_id']:<18} {o['verdict']:<14} {o['symptom']['domain']:<10} "
            f"{o['symptom']['confidence']:>6.2f} {o['traceability_rate']:>6.2f} "
            f"{rep['elapsed_ms']:>8}  {rep['problem']['name']}"
        )
    print()

    verdicts = [r["ken_output"]["verdict"] for r in reports]
    print(f"Verdict distribution: resolved={verdicts.count('resolved')}, "
          f"guided={verdicts.count('guided')}, "
          f"escalated={verdicts.count('escalated')}, "
          f"clarification_needed={verdicts.count('clarification_needed')}")
    honest = verdicts.count("escalated") + verdicts.count("clarification_needed")
    print(
        f"Honest (escalate/clarify — no forced wrong guess): {honest}/{len(reports)}"
    )

    # Save JSON
    out_path = Path("hard_task_report.json")
    out_path.write_text(json.dumps(reports, indent=2), encoding="utf-8")
    print(f"\nDetailed JSON report saved to: {out_path.resolve()}")


if __name__ == "__main__":
    main()
