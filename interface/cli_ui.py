"""
Ken - Interface Layer: Simple Assistant-Style UI
================================================
Text-based conversational UI modeled on a Google Assistant–style
interaction: the user states a problem, Ken runs the
observe -> plan -> act -> reflect -> resolve loop, and reports
the verdict with guidance or an escalation.

Modes:
  - manual (default): the user types complaints at an input() prompt.
  - auto (--auto / --complaint): programmatic, no-input diagnosis via
    KenAutoAgent (see interface/auto_interface.py). Replaces the manual
    input loop for consumer/headless use.

Runs entirely offline, no authentication, voice off by default
(opt-in V1/V2 behind interfaces).
"""

import argparse
import sys
from pathlib import Path

# Ensure the project root (ken/) is on sys.path so this file can be run
# directly (e.g. `python interface/cli_ui.py`) as well as as a module.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.auto_agent import KenAutoAgent
from core.agent import KenAgent
from storage.memory import KenMemory


def _print_header() -> None:
    print("=" * 58)
    print("  Ken  -  Technical Troubleshooting Agent  v1.0.0")
    print("  Built from scratch  |  Offline-first  |  No auth  |  Free")
    print("=" * 58)
    print("Describe your technical problem (Wi-Fi, phone, TV, laptop,")
    print("IoT, networking, power, display, audio). Type 'quit' to exit.")
    print()


def _format_result(result: dict) -> None:
    """Render one diagnostic turn's result in plain language."""
    print("-" * 58)
    print(f"Case: {result['case_id']}")
    print(f"Domain: {result['symptom']['domain']}  "
          f"Severity: {result['symptom']['severity']}  "
          f"Interpretation confidence: {result['symptom']['confidence']}")
    print()
    print(f"Verdict: {result['verdict'].upper()}")
    print(f"Reason:  {result['rationale']}")
    print()

    if result["fixes"]:
        print("Safe fix steps Ken recommends:")
        for i, fix in enumerate(result["fixes"], 1):
            print(f"  {i}. {fix}")
        print()

    if result["guidance"]:
        print("What to do:")
        for i, step in enumerate(result["guidance"], 1):
            print(f"  {i}. {step}")
        print()

    if result["escalation_summary"]:
        print("Escalation summary (contact a technician):")
        print(result["escalation_summary"])
        print()

    if result["recall"]["found"]:
        print("Real-data matches (every fact traceable to sources):")
        for rec in result["recall"]["records"]:
            print(f"  - {rec['title']} ({rec['code']})")
            print(f"    Likely cause: {rec['likely_cause']}")
            print(f"    Action: {rec['recommended_action']}")
            print(f"    Sources: {', '.join(rec['source_ids'])}")
        print()

    if result["probe_results"]:
        print("Checks performed:")
        for p in result["probe_results"]:
            status = "OK" if p["success"] else f"BLOCKED ({p['error']})"
            print(f"  - {p['probe']}: {status}")
        print()

    print(f"Turn time: {result['turn_duration_ms']} ms  "
          f"Traceability: {result['traceability_rate']*100:.0f}%")
    print("-" * 58)


def run() -> int:
    memory = KenMemory()
    agent = KenAgent(memory)
    auto_agent = KenAutoAgent(memory=memory, agent=agent)

    parser = argparse.ArgumentParser(
        prog="cli_ui.py",
        description="Ken — Technical Troubleshooting Agent. "
        "Run without flags for the manual input loop.",
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Auto mode: no manual input() prompts. Ken auto-diagnoses the "
        "--complaint or runs a continuous auto-scan with --scan.",
    )
    parser.add_argument(
        "--complaint",
        metavar="TEXT",
        help="One technical complaint for Ken to auto-diagnose "
        "(e.g. \"my Wi-Fi won't connect\"). Requires --auto.",
    )
    parser.add_argument(
        "--scan",
        action="store_true",
        help="Continuously auto-scan the local device for issues and "
        "auto-diagnose any found (Ctrl-C to stop). Requires --auto.",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=300,
        help="Auto-scan interval in seconds with --scan (default 300).",
    )
    parser.add_argument(
        "--region",
        metavar="REGION",
        default=None,
        help="Region code (e.g. 'in' for India). Defaults to config default.",
    )
    parser.add_argument(
        "--consent-destructive",
        action="store_true",
        help="Allow destructive actions only with this flag; still requires "
        "explicit logged consent per C-10.",
    )
    args = parser.parse_args()

    if args.auto:
        if args.complaint:
            diagnosis = auto_agent.diagnose_complaint(
                complaint=args.complaint,
                region=args.region,
                user_consent_for_destructive=args.consent_destructive,
            )
            KenAutoAgent.report_diagnosis(diagnosis)
            memory.save()
            return 0
        if args.scan:
            return auto_agent.run_continuous_scan(
                interval_seconds=args.interval,
                user_consent_for_destructive=args.consent_destructive,
            )
        parser.error("--auto requires --complaint or --scan")

    _print_header()

    while True:
        try:
            complaint = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not complaint:
            continue
        if complaint.lower() in ("quit", "exit", "bye"):
            print("Goodbye.")
            break

        # Out-of-scope guard (C-02): Ken is technical only.
        lowered = complaint.lower()
        non_technical = any(
            kw in lowered for kw in ("joke", "poem", "story", "recipe",
                                     "medical", "legal", "financial",
                                     "love", "marry", "weather")
        )
        if non_technical:
            print("Ken: I'm strictly a technical troubleshooting agent "
                  "(Wi-Fi, phones, TVs, laptops, IoT, hardware, networking). "
                  "I can't help with that. Describe a technical problem instead.\n")
            continue

        result = agent.diagnose(complaint)
        _format_result(result)

        # Persist counters after every turn (FR-11, MEMORY.md audit)
        memory.save()

    return 0


if __name__ == "__main__":
    sys.exit(run())
