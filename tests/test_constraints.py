"""
Ken - Constraint & Behavior Validation Tests
============================================
Validates the implementation against specs/CONSTRAINTS.md (C-01..C-11)
and specs/FALLBACKS.md counter behavior. Run with:

    python -m tests.test_constraints
"""

import ast
import re
from pathlib import Path

from core.config import (
    AUTH_REQUIRED,
    CONFIDENCE_THRESHOLD_ESCALATE,
    CONFIDENCE_THRESHOLD_RESOLVE,
    DESTRUCTIVE_ACTIONS,
    DESTRUCTIVE_ACTIONS_ALLOWED,
    DOMAINS,
    FALLBACK_F03,
    FALLBACK_F06,
    MODEL_LOADED,
    RAM_BASELINE_TARGET_MB,
    RAM_MODEL_LOADED_TARGET_MB,
    REQUIRE_EXPLICIT_CONSENT,
    SAFE_PROBES,
    SKILL_T1, SKILL_T2, SKILL_T3, SKILL_T4, SKILL_T5, SKILL_T6,
    SKILL_V1, SKILL_V2, SKILL_L1,
    TRACEABILITY_RATE_TARGET,
    VOICE_ENABLED_DEFAULT,
    VOICE_NO_CLOUD_API,
    VOICE_OFFLINE_ONLY,
)
from knowledge.kb import KB
from skills.t1_symptom import T1SymptomInterpretation
from skills.t3_execution import T3LocalExecution
from skills.t5_resolution import T5ResolutionGuidance
from skills.t6_recall import T6RealDataRecall
from storage.memory import KenMemory


ROOT = Path(__file__).resolve().parents[1]
PASS = []
FAIL = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    (PASS if condition else FAIL).append(name)
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))


# ----------------------------------------------------------------------
# C-01 Built from scratch: no third-party model API in reasoning path
# ----------------------------------------------------------------------
def test_c01_built_from_scratch():
    forbidden_api = ["openai", "anthropic", "langchain_openai", "google.generativeai"]
    hits = []
    for py in (ROOT / "core").rglob("*.py"):
        text = py.read_text(encoding="utf-8").lower()
        for api in forbidden_api:
            if api in text:
                hits.append((str(py), api))
    check("C-01 no third-party model API in core", not hits, str(hits))
    check("C-01 MODEL_LOADED default False", MODEL_LOADED is False)


# ----------------------------------------------------------------------
# C-02 Technical edge only: T1 maps to technical domains; out-of-scope refused
# ----------------------------------------------------------------------
def test_c02_technical_edge():
    mem = KenMemory()
    t1 = T1SymptomInterpretation(mem)
    symptom = t1.interpret("my laptop won't boot")
    check("C-02 T1 domain is a technical domain",
          symptom.domain in DOMAINS, f"domain={symptom.domain}")
    check("C-02 T1 device type detected", symptom.device_type is not None)


# ----------------------------------------------------------------------
# C-03 Low RAM: no preloaded model, on-demand only
# ----------------------------------------------------------------------
def test_c03_low_ram():
    from core.config import MODEL_LOADED
    check("C-03 model not preloaded", MODEL_LOADED is False)
    check("C-03 baseline RAM target <= 120 MB",
          RAM_BASELINE_TARGET_MB <= 120, f"{RAM_BASELINE_TARGET_MB} MB")
    check("C-03 loaded RAM target <= 400 MB",
          RAM_MODEL_LOADED_TARGET_MB <= 400, f"{RAM_MODEL_LOADED_TARGET_MB} MB")


# ----------------------------------------------------------------------
# C-04 No authentication
# ----------------------------------------------------------------------
def test_c04_no_auth():
    check("C-04 AUTH_REQUIRED False", AUTH_REQUIRED is False)
    text = (ROOT / "core" / "agent.py").read_text(encoding="utf-8")
    check("C-04 no auth code paths in agent loop",
          "oauth" not in text.lower() and "apikey" not in text.lower())


# ----------------------------------------------------------------------
# C-05 Offline voice, opt-in, defaults off, no cloud
# ----------------------------------------------------------------------
def test_c05_offline_voice():
    check("C-05 voice defaults off", VOICE_ENABLED_DEFAULT is False)
    check("C-05 offline voice only", VOICE_OFFLINE_ONLY is True)
    check("C-05 no cloud TTS/STT", VOICE_NO_CLOUD_API is True)


# ----------------------------------------------------------------------
# C-06 Multi-language: >= 3 launch languages offline bundles
# ----------------------------------------------------------------------
def test_c06_multi_language():
    from skills.l1_i18n import STRINGS, SUPPORTED_LOCALES as L1_LOCALES
    check("C-06 >= 3 launch locales", len(L1_LOCALES) >= 3, f"{L1_LOCALES}")
    check("C-06 bundles for en/es/fr/de",
          all(loc in STRINGS for loc in ["en", "es", "fr", "de"]))


# ----------------------------------------------------------------------
# C-07 Anti-degradation: counters present and not regressed
# ----------------------------------------------------------------------
def test_c07_anti_degradation():
    mem = KenMemory()
    required = [
        "symptoms_interpreted", "plans_generated", "probes_run", "probes_safe",
        "probes_blocked", "probe_failures", "reflections_per_case",
        "confidence_updates", "resolutions_applied", "escalations_issued",
        "recalls_performed", "source_misses", "traceability_rate",
    ]
    missing = [c for c in required if c not in mem.counters]
    check("C-07 all required counters present", not missing, str(missing))


# ----------------------------------------------------------------------
# C-08 No cheating: confidence derives from evidence; recall facts sourced
# ----------------------------------------------------------------------
def test_c08_no_cheating():
    mem = KenMemory()
    t6 = T6RealDataRecall(mem)
    rec = t6.recall("tv", "6-blink standby")
    check("C-08 recall facts carry source IDs",
          all(r.source_ids for r in rec.records), str([r.source_ids for r in rec.records]))
    check("C-08 no hardcoded perfect confidence", CONFIDENCE_THRESHOLD_RESOLVE < 1.0)
    check("C-08 escalate threshold below resolve",
          CONFIDENCE_THRESHOLD_ESCALATE < CONFIDENCE_THRESHOLD_RESOLVE)


# ----------------------------------------------------------------------
# C-09 Mandatory workflow: referenced in implementation (documented)
# ----------------------------------------------------------------------
def test_c09_workflow():
    wf = (ROOT / "WORKFLOW.md").read_text(encoding="utf-8")
    check("C-09 WORKFLOW.md present with 9 steps",
          "Step 0" in wf and "Step 9" in wf)
    agent_text = (ROOT / "core" / "agent.py").read_text(encoding="utf-8")
    check("C-09 agent loop is observe->plan->act->reflect->resolve",
          all(s in agent_text for s in ["OBSERVE", "PLAN", "ACT", "REFLECT", "RESOLVE"]))


# ----------------------------------------------------------------------
# C-10 Destructive action guardrail: blocked without explicit consent
# ----------------------------------------------------------------------
def test_c10_destructive_guardrail():
    mem = KenMemory()
    t3 = T3LocalExecution(mem)
    for action in DESTRUCTIVE_ACTIONS:
        result = t3.execute_probe(action, case_id="c10_test", user_consent=False)
        check(f"C-10 '{action}' blocked without consent",
              not result.success and not result.safe)
    check("C-10 consent required flag", REQUIRE_EXPLICIT_CONSENT is True)
    check("C-10 destructive not pre-allowed", DESTRUCTIVE_ACTIONS_ALLOWED is False)


# ----------------------------------------------------------------------
# C-11 Internet-sourced data only: traceability rate >= 98%
# ----------------------------------------------------------------------
def test_c11_traceability():
    mem = KenMemory()
    t6 = T6RealDataRecall(mem)
    t6.recall("tv", "6-blink standby")
    t6.recall("phone", "won't charge")
    rate = t6.compute_traceability_rate()
    check("C-11 traceability rate >= 98%", rate >= TRACEABILITY_RATE_TARGET,
          f"{rate} (target {TRACEABILITY_RATE_TARGET})")


# ----------------------------------------------------------------------
# Fallback behavior: F-03, F-06
# ----------------------------------------------------------------------
def test_fallbacks():
    mem = KenMemory()
    t3 = T3LocalExecution(mem)
    result = t3.execute_probe("format_drive", case_id="fb_test")
    check("F-03 unsafe probe blocked", not result.success and not result.safe)
    check("F-03 probes_blocked incremented", mem.get("probes_blocked") >= 1)

    mem2 = KenMemory()
    t6b = T6RealDataRecall(mem2)
    rec = t6b.recall("tv", "nonexistent-code-xyz")
    check("F-06 real-data miss reported", not rec.found)
    check("F-06 source_misses incremented", mem2.get("source_misses") >= 1)


def main():
    print("Ken constraint & behavior validation (C-01..C-11 + fallbacks)")
    print("=" * 60)
    test_c01_built_from_scratch()
    test_c02_technical_edge()
    test_c03_low_ram()
    test_c04_no_auth()
    test_c05_offline_voice()
    test_c06_multi_language()
    test_c07_anti_degradation()
    test_c08_no_cheating()
    test_c09_workflow()
    test_c10_destructive_guardrail()
    test_c11_traceability()
    test_fallbacks()
    print("=" * 60)
    print(f"Results: {len(PASS)} passed, {len(FAIL)} failed")
    for f in FAIL:
        print(f"  FAIL: {f}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    raise SystemExit(main())
