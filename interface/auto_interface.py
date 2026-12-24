"""
Ken - Auto Interface Layer
===========================

Automated interface for Ken that replaces the manual Python input() loop in
interface/cli_ui.py. Complaints come from command-line arguments or from
Ken's own auto-probing of the local device — no `input("You: ")` prompts
are ever shown.

Usage:
    # One-shot auto diagnosis of a user complaint (programmatic intake)
    python interface/auto_interface.py --complaint "my Wi-Fi won't connect"

    # Continuous background auto-scan of the local device
    python interface/auto_interface.py --scan --interval 300

    # Run both: diagnose a complaint, then keep auto-scanning
    python interface/auto_interface.py --complaint "phone won't charge" --scan

All Ken safety guardrails (C-01 through C-11) remain enforced: no guessing,
no destructive action without consent, confidence <70% routes to human,
kill switch, session isolation, pre-execution probe validation.
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional

# Ensure the project root (ken/) is on sys.path so this file can be run
# directly (e.g. `python interface/auto_interface.py`) as well as as a
# module.
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.auto_agent import KenAutoAgent
from storage.memory import KenMemory


class AutoInterface:
    """
    Automated interface layer for Ken.

    Wraps KenAutoAgent and exposes two consumer-friendly entry points:
      - run_single(complaint)      -> one-shot auto diagnosis
      - run_continuous(interval)   -> background auto-scan loop

    Neither entry point uses input(). Complaints are supplied by the
    caller (CLI args, another program, or Ken's auto-probe findings).
    """

    def __init__(self, memory: Optional[KenMemory] = None) -> None:
        self.memory = memory or KenMemory()
        self.auto_agent = KenAutoAgent(memory=self.memory)

    def run_single(
        self,
        complaint: str,
        case_id: Optional[str] = None,
        user_consent_for_destructive: bool = False,
        region: Optional[str] = None,
    ) -> int:
        """
        One-shot auto diagnosis of a complaint.

        Prints the auto-friendly report and returns 0. If Ken needs more
        information (clarification_needed) the report lists the questions
        and returns 0 so the caller can re-invoke with answers.
        """
        diagnosis = self.auto_agent.diagnose_complaint(
            complaint=complaint,
            case_id=case_id,
            user_consent_for_destructive=user_consent_for_destructive,
            region=region,
        )
        KenAutoAgent.report_diagnosis(diagnosis)
        self.memory.save()
        return 0

    def run_continuous(
        self,
        interval_seconds: int = 300,
        max_cases_per_scan: int = 5,
        user_consent_for_destructive: bool = False,
    ) -> int:
        """
        Continuous background auto-scan loop.

        Ken auto-probes the local device, auto-diagnoses anomalies, and
        reports them. Runs until interrupted (Ctrl-C). No input() prompts.
        """
        return self.auto_agent.run_continuous_scan(
            interval_seconds=interval_seconds,
            max_cases_per_scan=max_cases_per_scan,
            user_consent_for_destructive=user_consent_for_destructive,
        )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="auto_interface.py",
        description="Ken Auto Interface — autonomous technical troubleshooting "
        "(no manual input prompts)",
    )
    parser.add_argument(
        "--complaint",
        metavar="TEXT",
        help="One technical complaint for Ken to auto-diagnose "
        "(e.g. \"my Wi-Fi won't connect\").",
    )
    parser.add_argument(
        "--scan",
        action="store_true",
        help="Continuously auto-scan the local device for issues and "
        "auto-diagnose any found (Ctrl-C to stop).",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=300,
        help="Auto-scan interval in seconds with --scan (default 300).",
    )
    parser.add_argument(
        "--case-id",
        metavar="ID",
        help="Optional case ID for the complaint diagnosis.",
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
        help="Allow destructive actions (format/flash/reset) only with this "
        "flag; still requires explicit logged consent per C-10.",
    )
    return parser


def main(argv: Optional[list] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    interface = AutoInterface()

    if args.complaint:
        return interface.run_single(
            complaint=args.complaint,
            case_id=args.case_id,
            user_consent_for_destructive=args.consent_destructive,
            region=args.region,
        )

    if args.scan:
        return interface.run_continuous(
            interval_seconds=args.interval,
            user_consent_for_destructive=args.consent_destructive,
        )

    # No action requested: show help and exit.
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
