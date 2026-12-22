"""
Ken - Core Configuration
========================
Configuration constants for Ken, an AI agent built from scratch.
All values aligned with specs/CONSTRAINTS.md and ARCHITECTURE.md.
"""

# --- Ken identity (C-01: Built from scratch) ---
KEN_VERSION = "1.0.0"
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
SUPPORTED_LOCALES = ["en", "es", "fr", "de"]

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
]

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

# --- Destructive actions (require explicit logged consent) ---
DESTRUCTIVE_ACTIONS = [
    "format",
    "flash",
    "factory_reset",
    "firmware_write",
]