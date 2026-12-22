# Ken — SKILLS.md (Agent Capabilities)

Ken's agentic capabilities, organized as versioned skills. Each skill is a bounded technical ability Ken exercises autonomously within the observe → plan → act → reflect → resolve loop. Every skill declares its counters, fallbacks, and the real-data sources it depends on.

## Core skills (built from scratch)

### T1 — Symptom Interpretation
Maps a user's free-form complaint ("Wi-Fi not working", "screen is black", "phone gets hot") to a structured technical symptom: domain, device type, severity, and initial hypothesis set.
- **Counters:** `symptoms_interpreted`, `interpretation_confidence_avg`, `interpretation_fallbacks`
- **Fallback:** Rule-based keyword/domain matcher when model confidence < threshold; escalate to "contact a technician" if unresolved after 2 fallback attempts.
- **Real-data source:** vendor symptom taxonomies, support ticket categorizations, and internet-sourced repair data (see `TRAINING_SOURCES.md`; research via AgentReach for Claude Code)

### T2 — Diagnostic Planning
Generates an ordered diagnostic plan given a symptom. Orders checks by cost, safety, and expected information gain. Maintains a hypothesis set with confidence scores.
- **Counters:** `plans_generated`, `plan_checks_avg`, `plan_pivots`, `plan_abandoned`
- **Fallback:** Static cheapest-first checklist from `specs/` knowledge base when planner is uncertain.
- **Real-data source:** documented diagnostic flows, repair decision trees

### T3 — Local Execution (Safe Probes)
Runs safe, non-destructive local probes: ping, port scan, Wi-Fi/adapter status, log tail, battery/charger state, storage usage, LED/blink-code interpretation. Never formats, flashes, factory-resets, or overwrites firmware without explicit, logged user consent.
- **Counters:** `probes_run`, `probes_safe`, `probes_blocked`, `probe_failures`
- **Fallback:** Skip unsafe probe, log block reason, proceed to next safest check; escalate if no safe path remains.
- **Real-data source:** vendor service procedures, safe-command allowlists

### T4 — Evidence Reasoning & Reflection
Weighs check results for/against each hypothesis; updates confidence via weighted evidence; decides continue / pivot / conclude. Tracks uncertainty and triggers fallbacks when confidence stalls.
- **Counters:** `reflections_per_case`, `confidence_updates`, `hypothesis_pivots`, `reflection_stalls`
- **Fallback:** Revert to last known-good hypothesis; request additional user observation; escalate if confidence cannot rise above threshold.
- **Real-data source:** documented fix success rates, root-cause distributions

### T5 — Resolution & Guidance
Applies a safe fix (toggle setting, reconnect, power-cycle guidance) or produces clear step-by-step user guidance. Issues a verified "contact a technician" verdict with rationale when beyond remote repair.
- **Counters:** `resolutions_applied`, `resolutions_guided`, `escalations_issued`, `resolution_success_rate`
- **Fallback:** If no safe fix is known, output verified escalation with symptom summary and recommended technician type.
- **Real-data source:** anonymized real resolution records, technician escalation guidelines

### T6 — Real-Data Recall
Looks up error codes, LED blink codes, known issues, firmware versions, and safe procedures from Ken's trained real-data knowledge base. Every returned fact is traceable to a source in `TRAINING_SOURCES.md`.
- **Counters:** `recalls_performed`, `cache_hits`, `source_misses`, `traceability_rate`
- **Fallback:** Return "no real-data evidence found" — never guess; offer escalation path.
- **Real-data source:** all sources in `TRAINING_SOURCES.md`

## Optional skills (voice / i18n)

### V1 — Offline Speech-to-Text (opt-in)
Transcribes user speech locally. Off by default.
- **Counters:** `stt_requests`, `stt_confidence_avg`, `stt_fallbacks_to_text`
- **Fallback:** Fall back to text input; never block diagnosis on voice failure.
- **Real-data source:** Vosk / Whisper.cpp tiny language models

### V2 — Offline Text-to-Speech (opt-in)
Speaks Ken's guidance aloud locally. Good quality, no cloud API. Off by default.
- **Counters:** `tts_requests`, `tts_failures`, `tts_fallbacks_to_text`
- **Fallback:** Fall back to text-only output; never block diagnosis on voice failure.
- **Real-data source:** Piper .onnx voices, platform TTS (Android TTS API / Windows SAPI)

### L1 — Multi-Language
UI strings, diagnostic content, and voice prompts in multiple languages via externalized bundles.
- **Counters:** `locales_loaded`, `string_misses`, `fallback_to_en`
- **Fallback:** Fall back to English bundle; log missing-string counter.
- **Real-data source:** translated technical documentation, vendor multilingual manuals

## Out of scope (not Ken skills)

- General conversation / chitchat
- Creative writing, coding for non-technical tasks
- Medical, legal, financial advice
- Non-technical personal assistance
- Any behavior contradicting "Ken is an AI agent built from scratch"
