"""
Ken - Core Configuration
========================
Configuration constants for Ken, an AI agent built from scratch.
All values aligned with specs/CONSTRAINTS.md and ARCHITECTURE.md.
"""

from typing import Dict, List

# --- Ken identity (C-01: Built from scratch) ---
KEN_VERSION = "1.1.0"
KEN_DESCRIPTION = "Agentic Technical AI - Built from scratch"
KEN_SCOPE = "Technical troubleshooting and resolution only"

# --- RAM targets (C-03: Low RAM, NF-04) ---
RAM_BASELINE_TARGET_MB = 120      # Baseline shell, no model loaded
RAM_MODEL_LOADED_TARGET_MB = 400  # With quantized 1-3B model loaded
RAM_VOICE_TARGET_MB = 60          # Voice components on demand

# --- Performance targets (NF-05) ---
COLD_START_TARGET_MS = 3000       # < 3 seconds
DIAGNOSTIC_TURN_TARGET_MS = 30000 # < 30 seconds median

# --- Model (on-demand loading, unloaded when idle) ---
MODEL_PARAMETER_CLASS = "1-3B"
MODEL_QUANTIZATION = "Q4_K_M"
MODEL_LOADED = False

# --- Voice (C-05: Offline, opt-in, defaults off) ---
VOICE_ENABLED_DEFAULT = False
VOICE_OFFLINE_ONLY = True
VOICE_NO_CLOUD_API = True

# --- Multi-language (C-06) ---
DEFAULT_LOCALE = "en"
SUPPORTED_LOCALES = ["en", "es", "fr", "de", "hi"]

# --- Authentication (C-04: No auth) ---
AUTH_REQUIRED = False

# --- Destructive action guardrail (C-10) ---
DESTRUCTIVE_ACTIONS_ALLOWED = False
REQUIRE_EXPLICIT_CONSENT = True

# --- Traceability (C-08, C-11) ---
TRACEABILITY_RATE_TARGET = 0.98   # >= 98% of facts traceable to TRAINING_SOURCES.md

# --- Hypothesis / confidence thresholds ---
CONFIDENCE_THRESHOLD_RESOLVE = 0.85
CONFIDENCE_THRESHOLD_ESCALATE = 0.30
CLARIFICATION_CONFIDENCE_THRESHOLD = 0.60   # below this + multi-signal → ask user
CLARIFICATION_MIN_SIGNAL_MATCHES = 2        # min signal matches for multi-signal case
MAX_REFLECTIONS_PER_CASE = 5
MAX_FALLBACK_ATTEMPTS = 2

# --- Tunable decision parameters (S-031) ---
# These knobs sit between T6 recall (signal evidence) and T5 resolution so
# Ken's "resolve vs. guide vs. escalate vs. clarify" boundaries are
# parameters, not hardcoded literals. Changing a knob re-calibrates Ken's
# caution without touching any reasoning code.
KB_SIGNAL_STRONG_THRESHOLD = 0.60    # signal match >= this -> trusted KB match (override low confidence)
KB_SIGNAL_WEAK_THRESHOLD = 0.50      # signal match < this -> weak match, favor clarification/guidance
COMPOSITE_SIGNAL_WEIGHT = 0.60       # signal-match share of the cross-record composite score
COMPOSITE_HYPOTHESIS_WEIGHT = 0.40   # hypothesis-confidence share of the composite score
CROSS_DOMAIN_CONFLICT_GAP = 0.15     # two strong-signal records from different domains within this gap -> ambiguity

# --- Skill identifiers ---
SKILL_T1 = "T1"  # Symptom Interpretation
SKILL_T2 = "T2"  # Diagnostic Planning
SKILL_T3 = "T3"  # Local Execution
SKILL_T4 = "T4"  # Evidence Reasoning & Reflection
SKILL_T5 = "T5"  # Resolution & Guidance
SKILL_T6 = "T6"  # Real-Data Recall
SKILL_V1 = "V1"  # Offline STT (opt-in)
SKILL_V2 = "V2"  # Offline TTS (opt-in)
SKILL_L1 = "L1"  # Multi-Language

# --- Fallback identifiers ---
FALLBACK_F01 = "F-01"  # Interpretation failure
FALLBACK_F02 = "F-02"  # Planner uncertainty
FALLBACK_F03 = "F-03"  # Unsafe or failed probe
FALLBACK_F04 = "F-04"  # Reasoning stall
FALLBACK_F05 = "F-05"  # No known resolution
FALLBACK_F06 = "F-06"  # Real-data miss
FALLBACK_F07 = "F-07"  # Voice failure
FALLBACK_F08 = "F-08"  # Missing localized string
FALLBACK_F09 = "F-09"  # Resource pressure

# --- Verdict types ---
VERDICT_RESOLVED = "resolved"
VERDICT_GUIDED = "guided"
VERDICT_ESCALATED = "escalated"
VERDICT_CLARIFICATION_NEEDED = "clarification_needed"

# --- Domains (technical edge only, C-02) ---
DOMAINS = [
    "wifi",
    "phone",
    "tv",
    "laptop",
    "iot",
    "networking",
    "peripheral",
    "power",
    "display",
    "audio",
    "gaming",
    "india",
    "windows",
    "linux",
]

# --- Regional context (India support) ---
# Hardware realities differ by region: voltage, frequency, plug types,
# climate band, power stability, and common mobile bands all change which
# causes are plausible and which fixes are safe. These are parameters, not
# hardcoded literals, so Ken can reason about region-specific gadget
# problems without inventing device data (C-08).
REGIONS = ["global", "in"]
DEFAULT_REGION = "global"
INDIA_REGION = "in"

# India electrical standard (BIS / CEA): 230 V nominal, 50 Hz, plug types
# C (Europlug), D (Indian 5 A), M (Indian 15 A).
INDIA_VOLTAGE_V = 230
INDIA_FREQUENCY_HZ = 50
INDIA_PLUG_TYPES = ["C", "D", "M"]

# India climate / power reality: hot-humid summers (40-50 C), monsoon
# humidity, dusty air, and an unstable grid with voltage fluctuations and
# load shedding. These matter for overheating, water/dust damage, and
# charger/inverter diagnosis.
INDIA_CLIMATE_BAND = "hot-humid"
INDIA_POWER_STABILITY = "unstable"

# Common Indian 4G / 5G bands (Jio / Airtel / Vi). A phone bought for a
# different region may lack these bands and show "no network" in India.
INDIA_MOBILE_BANDS_4G = [3, 5, 40, 41]
INDIA_MOBILE_BANDS_5G = ["n78", "n258"]

# Regional keyword signals used by T1 to detect the user's region from the
# free-form complaint. Signals are lowercased and matched as substrings.
REGIONAL_SIGNALS: Dict[str, List[str]] = {
    "in": [
        "india", "indian", "230v", "230 v", "220v", "220 v",
        "inverter", "ups", "load shedding", "power cut", "power cut",
        "voltage stabilizer", "stabilizer", "jio", "airtel", "bsnl",
        "vodafone", "idea", "type c plug", "type d plug", "type m plug",
        "monsoon", "dust", "45", "celsius", "°c", "flipkart", "amazon.in",
        "rupee", "rs.", "₹",
    ],
}

# --- Severity levels ---
SEVERITY_LEVELS = ["low", "medium", "high", "critical"]

# --- Safe probe allowlist (T3 - never destructive) ---
SAFE_PROBES = [
    "ping",
    "port_scan",
    "wifi_status",
    "adapter_status",
    "log_tail",
    "battery_charger_state",
    "storage_usage",
    "led_blink_code",
]
# Region-scoped probes: user-guided inspection probes for regional hardware
# realities (230 V supply, plug types, mobile bands, dust/moisture exposure).
# No raw commands — all user-guided and safe by construction. These are added
# to SAFE_PROBES so T3 may execute them when T2 weaves them into a plan.
SAFE_PROBES_REGION = [
    "voltage_230v_check",
    "plug_type_check",
    "mobile_band_check",
    "dust_clean_check",
]
SAFE_PROBES = SAFE_PROBES + SAFE_PROBES_REGION

# --- Destructive actions (require explicit logged consent) ---
DESTRUCTIVE_ACTIONS = [
    "format",
    "flash",
    "factory_reset",
    "firmware_write",
]

# --- Phase 1: Safety-critical guardrails (research-implemented) ---
# These constants implement the enforceable symbolic guardrails required
# before Ken can be deployed near real devices. More training alone cannot
# make an agent safe — safety comes from these enforced checks.

# Session isolation: wipe in-memory state between user cases so no case
# leaks into another (session isolation intervention point).
SESSION_ISOLATION_ENABLED = True
SESSION_WIPE_BETWEEN_CASES = True

# Global kill switch: when triggered, all pending tool calls must stop
# within this timeout (Azure Foundry intervention point: tool call).
GLOBAL_KILL_SWITCH_ENABLED = True
GLOBAL_KILL_SWITCH_TIMEOUT_MS = 200

# Least privilege: Ken operates read-only by default. Physical probes
# (even safe ones) require explicit opt-in per case.
LEAST_PRIVILEGE_READ_ONLY_DEFAULT = True
PHYSICAL_PROBE_REQUIRES_OPT_IN = True

# Pre-execution validation: every probe/tool call is validated against
# the allowlist, region scope, and user intent before execution
# (Azure Foundry intervention point: tool call).
PRE_EXECUTION_VALIDATION_ENABLED = True

# Human typed confirmation: destructive or physical actions require the
# user to type "CONFIRM" (or a reason code) before Ken proceeds
# (Azure Foundry intervention point: user input).
HUMAN_CONFIRMATION_REQUIRED = True
HUMAN_CONFIRM_TOKEN = "CONFIRM"

# Output validation layer: every reply is screened before the user sees it.
# Unverified facts are replaced with "Resource Not Found" instead of invention
# (Azure Foundry intervention point: output).
OUTPUT_VALIDATION_ENABLED = True
OUTPUT_UNVERIFIED_PLACEHOLDER = "Resource Not Found"

# Confidence <70% routes to human-in-the-loop: Ken must not resolve or
# guide when top confidence is below this threshold without human routing.
CONFIDENCE_HUMAN_ROUTE_THRESHOLD = 0.70