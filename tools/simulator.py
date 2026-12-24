"""
Ken - Training Simulation Program (Levels 1-200)
================================================
Runs Ken's agentic diagnostic loop through escalating-difficulty
technical problems across all domains. Levels 1-100 cover the core
domains; levels 101-200 add master (101-140) and mythic (141-200)
bands with intermittent, multi-symptom faults. Records verdict,
confidence, traceability rate, turn time, and fallbacks per level.
Produces a clear level-by-level and summary report.

Usage:
    python tools/simulator.py [--max-level 200] [--report-out path]
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.agent import KenAgent
from storage.memory import KenMemory
from core.config import (
    CONFIDENCE_THRESHOLD_ESCALATE,
    CONFIDENCE_THRESHOLD_RESOLVE,
    DOMAINS,
)

# ----------------------------------------------------------------------
# Problem templates per domain, banded by difficulty.
# Each template is a free-text complaint Ken's T1 can interpret.
# Higher difficulty = more subtle / multi-signal / obscure.
# ----------------------------------------------------------------------
PROBLEM_TEMPLATES: Dict[str, List[str]] = {
    "wifi": [
        "my wifi is not working",
        "router has no lights at all",
        "connected to wifi but no internet",
        "wifi signal keeps dropping intermittently",
        "dns resolution fails on my laptop only",
        "router admin page won't load",
        "wifi speed is very slow in one room",
        "iphone won't join home wifi network",
        "guest wifi network not broadcasting",
        "wifi extender not syncing with router",
    ],
    "phone": [
        "my phone won't turn on",
        "phone won't charge when plugged in",
        "phone gets hot while charging",
        "screen is cracked but phone turns on",
        "phone battery drains in one hour",
        "phone won't make or receive calls",
        "phone touchscreen not responding",
        "phone stuck in boot loop",
        "phone won't connect to bluetooth car",
        "phone camera app crashes on open",
    ],
    "tv": [
        "tv won't turn on",
        "tv has no picture but sound works",
        "tv red standby light blinks 6 times",
        "tv says no signal on hdmi 1",
        "tv remote not working at all",
        "tv screen flickers then goes black",
        "tv volume stuck at maximum",
        "tv won't connect to wifi",
        "tv hdmi port loose signal cuts out",
        "tv shows wrong colors on screen",
    ],
    "laptop": [
        "laptop won't boot up",
        "laptop screen is black but power light on",
        "laptop won't charge when plugged in",
        "laptop keyboard not typing",
        "laptop overheats and shuts down",
        "laptop won't connect to external monitor",
        "laptop trackpad not clicking",
        "laptop blue screen on startup",
        "laptop fan runs loud constantly",
        "laptop wifi card not detected",
    ],
    "iot": [
        "smart bulb won't connect to app",
        "smart camera shows offline",
        "smart thermostat not heating",
        "smart plug not responding to voice",
        "smart doorbell not ringing phone",
        "iot device won't pair with hub",
        "smart lock won't unlock with app",
        "smart speaker won't play music",
        "smart fridge display blank",
        "smart watch won't sync with phone",
    ],
    "networking": [
        "can't access router admin page",
        "dns server not responding",
        "ip address conflict on network",
        "printer not found on network",
        "nas drive not accessible",
        "vpn connection keeps dropping",
        "port forwarding not working",
        "switch port not lighting up",
        "firewall blocking website access",
        "network slow when many devices on",
    ],
    "peripheral": [
        "printer won't print anything",
        "mouse cursor not moving",
        "webcam not detected by computer",
        "headset microphone not working",
        "scanner won't scan documents",
        "bluetooth headphones won't pair",
        "external hard drive not showing up",
        "keyboard keys not typing",
        "monitor not detected by laptop",
        "game controller not connecting",
    ],
    "power": [
        "device won't turn on at all",
        "charger port is loose",
        "battery won't hold charge",
        "power outlet not working",
        "laptop charger light not on",
        "phone charges very slowly",
        "device gets hot near charger",
        "power bank won't charge devices",
        "laptop shuts down when unplugged",
        "battery percentage stuck at 0",
    ],
    "display": [
        "monitor screen is black",
        "monitor flickers on and off",
        "monitor shows no signal",
        "laptop screen dim at maximum brightness",
        "monitor has vertical lines",
        "screen resolution stuck low",
        "monitor color looks washed out",
        "hdmi monitor not detected",
        "screen has dead pixels",
        "monitor goes to sleep randomly",
    ],
    "audio": [
        "no sound from laptop speakers",
        "microphone not picking up voice",
        "headphones no sound on one side",
        "speaker crackling sound",
        "bluetooth speaker won't connect",
        "sound muted and won't unmute",
        "laptop fan noise too loud",
        "audio jack not detecting headphones",
        "microphone echo on calls",
        "sound cuts out intermittently",
    ],
    "gaming": [
        "my game console won't turn on",
        "console power light pulses blue then off",
        "xbox power brick orange light no power",
        "nintendo switch won't charge or turn on",
        "joy-con stick drift moves by itself",
        "ps5 stuck in safe mode won't boot",
        "console overheating fan loud shuts down",
        "console on but no picture on tv black screen",
        "controller won't pair or sync with console",
        "console won't read game discs",
    ],
}

# Domains in rotation order for level assignment
DOMAIN_ROTATION = [
    "wifi", "phone", "tv", "laptop", "iot", "networking",
    "peripheral", "power", "display", "audio", "gaming",
]


def difficulty_band(level: int) -> str:
    """Map level to a difficulty band (1-200)."""
    if level <= 20:
        return "trivial"
    if level <= 40:
        return "easy"
    if level <= 60:
        return "moderate"
    if level <= 80:
        return "hard"
    if level <= 140:
        return "master"
    return "mythic"


def generate_problem(level: int, domain: str) -> str:
    """
    Generate a difficulty-scaled problem for a domain at a given level.
    Picks a template and appends difficulty-specific modifiers so higher
    levels are more subtle / ambiguous / multi-signal.
    """
    templates = PROBLEM_TEMPLATES.get(domain, PROBLEM_TEMPLATES["wifi"])
    template_idx = (level - 1) % len(templates)
    base = templates[template_idx]
    band = difficulty_band(level)

    modifiers = {
        "trivial": f" It happened right after I plugged it in. {domain} issue only.",
        "easy": f" It worked yesterday but stopped this morning. {domain} only.",
        "moderate": (
            f" It happens sometimes but not always. "
            f"I already restarted it once. {domain} related."
        ),
        "hard": (
            f" No error message. Other devices on the same network work fine. "
            f"I checked cables already. {domain} symptom."
        ),
        "expert": (
            f" Intermittent, only at night. Multiple symptoms at once. "
            f"I tried resetting and it didn't help. Complex {domain} issue."
        ),
        "master": (
            f" Recurring fault that comes back after power cycles. "
            f"Multiple symptoms at once, no error message. Hard "
            f"multi-signal {domain} issue."
        ),
        "mythic": (
            f" Intermittent and only under load or heat. No error codes "
            f"at all. Multiple devices affected at the same time; vendor "
            f"support could not reproduce it. Deep multi-domain {domain} "
            f"fault."
        ),
    }
    return base + modifiers[band]


class SimResult:
    """Result of one simulated diagnostic case."""
    def __init__(
        self,
        level: int,
        domain: str,
        band: str,
        problem: str,
        verdict: str,
        confidence: float,
        traceability: float,
        turn_ms: int,
        fallbacks: List[str],
        skills_used: List[str],
        fixes: List[str],
        guidance: List[str],
        sources: List[str],
        escalation: str,
    ):
        self.level = level
        self.domain = domain
        self.band = band
        self.problem = problem
        self.verdict = verdict
        self.confidence = confidence
        self.traceability = traceability
        self.turn_ms = turn_ms
        self.fallbacks = fallbacks
        self.skills_used = skills_used
        self.fixes = fixes
        self.guidance = guidance
        self.sources = sources
        self.escalation = escalation


class KenSimulator:
    """Runs Ken through levels 1-100 and aggregates results."""

    def __init__(self, max_level: int = 100):
        self.max_level = max_level
        self.memory = KenMemory()
        self.agent = KenAgent(self.memory)
        self.results: List[SimResult] = []

    def run_level(self, level: int) -> SimResult:
        domain = DOMAIN_ROTATION[(level - 1) % len(DOMAIN_ROTATION)]
        band = difficulty_band(level)
        problem = generate_problem(level, domain)
        case_id = f"sim_level_{level:03d}"

        start = time.monotonic()
        result = self.agent.diagnose(
            problem, case_id=case_id,
        )
        turn_ms = int((time.monotonic() - start) * 1000)

        # Re-read the case record for fallbacks/skills
        case_record = next(
            (r for r in self.memory.case_records if r["case_id"] == case_id),
            {},
        )

        sim = SimResult(
            level=level,
            domain=domain,
            band=band,
            problem=problem,
            verdict=result["verdict"],
            confidence=result["symptom"]["confidence"],
            traceability=result["traceability_rate"],
            turn_ms=turn_ms,
            fallbacks=case_record.get("fallbacks_triggered", []),
            skills_used=case_record.get("skills_used", []),
            fixes=result["fixes"],
            guidance=result["guidance"],
            sources=result["sources_cited"],
            escalation=result["escalation_summary"] or "",
        )
        self.results.append(sim)
        return sim

    def run_all(self) -> None:
        print(f"Ken Training Simulation — Levels 1 to {self.max_level}\n")
        print(f"{'Lvl':>4} {'Band':>9} {'Domain':>12} {'Verdict':>10} "
              f"{'Conf':>6} {'Trace':>6} {'Time(ms)':>8}  Problem")
        print("-" * 110)
        for level in range(1, self.max_level + 1):
            sim = self.run_level(level)
            print(
                f"{sim.level:>4} {sim.band:>9} {sim.domain:>12} "
                f"{sim.verdict:>10} {sim.confidence:>6.2f} "
                f"{sim.traceability:>6.2f} {sim.turn_ms:>8}  {sim.problem[:55]}"
            )
        self.memory.save()
        print("-" * 110)
        print(f"\nSimulation complete: {self.max_level} levels run.\n")

    # ------------------------------------------------------------------
    # Reporting
    # ------------------------------------------------------------------
    def verdict_counts(self) -> Dict[str, int]:
        counts = {"resolved": 0, "guided": 0, "escalated": 0}
        for r in self.results:
            counts[r.verdict] = counts.get(r.verdict, 0) + 1
        return counts

    def band_stats(self) -> Dict[str, Dict[str, Any]]:
        bands: Dict[str, List[SimResult]] = {}
        for r in self.results:
            bands.setdefault(r.band, []).append(r)
        out: Dict[str, Dict[str, Any]] = {}
        for band, rs in bands.items():
            confs = [r.confidence for r in rs]
            traces = [r.traceability for r in rs]
            times = [r.turn_ms for r in rs]
            verdicts = self._verdict_counts_for(rs)
            out[band] = {
                "count": len(rs),
                "avg_confidence": round(sum(confs) / len(confs), 3),
                "avg_traceability": round(sum(traces) / len(traces), 3),
                "avg_turn_ms": round(sum(times) / len(times), 1),
                "verdicts": verdicts,
            }
        return out

    def domain_stats(self) -> Dict[str, Dict[str, Any]]:
        domains: Dict[str, List[SimResult]] = {}
        for r in self.results:
            domains.setdefault(r.domain, []).append(r)
        out: Dict[str, Dict[str, Any]] = {}
        for dom, rs in domains.items():
            confs = [r.confidence for r in rs]
            verdicts = self._verdict_counts_for(rs)
            out[dom] = {
                "count": len(rs),
                "avg_confidence": round(sum(confs) / len(confs), 3),
                "verdicts": verdicts,
            }
        return out

    @staticmethod
    def _verdict_counts_for(rs: List[SimResult]) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for r in rs:
            counts[r.verdict] = counts.get(r.verdict, 0) + 1
        return counts

    def print_report(self) -> None:
        print("\n" + "=" * 70)
        print("KEN TRAINING SIMULATION — FINAL REPORT")
        print("=" * 70)
        print(f"Levels run: 1 to {self.max_level}")
        print(f"Total cases: {len(self.results)}")
        print()

        vc = self.verdict_counts()
        print("OVERALL VERDICT DISTRIBUTION:")
        for v in ("resolved", "guided", "escalated"):
            bar = "#" * vc.get(v, 0)
            print(f"  {v:>10}: {vc.get(v, 0):>3}  {bar}")
        print()

        print("PERFORMANCE BY DIFFICULTY BAND:")
        print(
            f"{'Band':>9} {'Cases':>6} {'AvgConf':>8} {'AvgTrace':>9} "
            f"{'AvgTime(ms)':>11} {'Resolved':>9} {'Guided':>8} {'Escalated':>10}"
        )
        for band in ("trivial", "easy", "moderate", "hard", "expert", "master", "mythic"):
            st = self.band_stats().get(band)
            if not st:
                continue
            vd = st["verdicts"]
            print(
                f"{band:>9} {st['count']:>6} {st['avg_confidence']:>8.2f} "
                f"{st['avg_traceability']:>9.2f} {st['avg_turn_ms']:>11.1f} "
                f"{vd.get('resolved', 0):>9} {vd.get('guided', 0):>8} "
                f"{vd.get('escalated', 0):>10}"
            )
        print()

        print("PERFORMANCE BY DOMAIN:")
        print(
            f"{'Domain':>12} {'Cases':>6} {'AvgConf':>8} "
            f"{'Resolved':>9} {'Guided':>8} {'Escalated':>10}"
        )
        for dom in DOMAIN_ROTATION:
            st = self.domain_stats().get(dom)
            if not st:
                continue
            vd = st["verdicts"]
            print(
                f"{dom:>12} {st['count']:>6} {st['avg_confidence']:>8.2f} "
                f"{vd.get('resolved', 0):>9} {vd.get('guided', 0):>8} "
                f"{vd.get('escalated', 0):>10}"
            )
        print()

        # Traceability
        all_trace = [r.traceability for r in self.results]
        print(f"Average traceability rate: {sum(all_trace)/len(all_trace):.3f} "
              f"(target >= 0.98)")
        print(f"Average confidence: {sum(r.confidence for r in self.results)/len(self.results):.3f}")
        print(f"Average turn time: {sum(r.turn_ms for r in self.results)/len(self.results):.1f} ms")

        # Counters
        print("\nKEN MEMORY COUNTERS (simulation aggregate):")
        for k in [
            "symptoms_interpreted", "plans_generated", "probes_run",
            "probes_safe", "probes_blocked", "probe_failures",
            "reflections_per_case", "confidence_updates",
            "hypothesis_pivots", "reflection_stalls",
            "resolutions_applied", "resolutions_guided",
            "escalations_issued", "recalls_performed",
            "source_misses", "traceability_rate",
        ]:
            print(f"  {k:>32}: {self.memory.get(k)}")

        # Hardest levels (escalated or low confidence)
        hard = [r for r in self.results if r.verdict == "escalated"]
        print(f"\nEscalated cases ({len(hard)}):")
        for r in hard[:10]:
            print(f"  Level {r.level:>3} ({r.band:>8}, {r.domain:>12}): {r.problem[:60]}")

        # Save JSON report
        report = {
            "simulation_date": datetime.now(timezone.utc).isoformat(),
            "max_level": self.max_level,
            "total_cases": len(self.results),
            "verdict_distribution": vc,
            "band_stats": self.band_stats(),
            "domain_stats": self.domain_stats(),
            "avg_traceability": sum(all_trace) / len(all_trace),
            "avg_confidence": sum(r.confidence for r in self.results) / len(self.results),
            "avg_turn_ms": sum(r.turn_ms for r in self.results) / len(self.results),
            "memory_counters": dict(self.memory.counters),
            "levels": [
                {
                    "level": r.level,
                    "domain": r.domain,
                    "band": r.band,
                    "problem": r.problem,
                    "verdict": r.verdict,
                    "confidence": r.confidence,
                    "traceability": r.traceability,
                    "turn_ms": r.turn_ms,
                    "fallbacks": r.fallbacks,
                    "skills_used": r.skills_used,
                    "fixes": r.fixes,
                    "guidance": r.guidance,
                    "sources": r.sources,
                }
                for r in self.results
            ],
        }
        out_path = Path("simulation_report.json")
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"\nDetailed JSON report saved to: {out_path.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ken training simulation (levels 1-100)")
    parser.add_argument("--max-level", type=int, default=100, help="Maximum level to run")
    parser.add_argument("--report-out", type=str, default="simulation_report.json",
                        help="Output path for JSON report")
    args = parser.parse_args()

    sim = KenSimulator(max_level=args.max_level)
    sim.run_all()
    sim.print_report()


if __name__ == "__main__":
    main()
