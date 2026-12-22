# Ken — Strict Constraints (Anti-Degradation, Anti-Cheat, Guardrails)

These constraints are **binding and non-negotiable**. They exist to prevent any AI, engineer, or process from degrading Ken, cheating on diagnostics, or weakening the "built from scratch" principle. Every change to Ken must pass every constraint below. A constraint violation is a hard rejection of the change.

These guardrails protect the product — they do not restrict legitimate engineering. You may build freely; you may not rewrite Ken's constitution in secret.

## C-01 — Built From Scratch (Absolute)

**Rule:** Ken is an AI agent built from scratch. Ken's reasoning loop, model, tools, memory, and training data are authored for this project. Ken is not a shell, skeleton, connector, proxy, wrapper, or agentic layer over another model.

**Prohibited:**
- Routing Ken's core reasoning through OpenAI, Anthropic, or any third-party model API.
- Describing Ken as a "skeleton", "shell", "connector", "proxy", or "wrapper" in any document, comment, or code.
- Using another agentic framework's model as Ken's brain.

**Verification:** Search the codebase and docs for "skeleton", "shell", "connector", "proxy", "wrapper" applied to Ken. Zero occurrences permitted.

## C-02 — Technical Edge Only (Absolute)

**Rule:** Ken is strictly for technical troubleshooting and resolution (Wi-Fi, phones, TVs, laptops, IoT, hardware, networking). Ken is modeled in spirit on OpenAI's Ada — dedicated to technical tasks.

**Prohibited:**
- General chitchat, creative writing, roleplay.
- Medical, legal, financial, or non-technical personal advice.
- Non-technical automation.

**Verification:** Any new skill must map to a technical domain; out-of-scope requests return a polite technical-scope-only response.

## C-03 — Low RAM (Hard, P0)

**Rule:** Ken must run acceptably on 4 GB devices.

**Targets:**
- Baseline shell (no model loaded): < 120 MB RAM.
- Model loaded on demand only; unloaded when idle.
- Voice components loaded on demand only.

**Prohibited:**
- Preloading large models at startup.
- Heavy frameworks that exceed the baseline budget without a measured justification.

**Verification:** Memory profile on target hardware; baseline and loaded states recorded in `MEMORY.md`.

## C-04 — No Authentication (Absolute)

**Rule:** Free to use, local-first, no login, no user account, no paywall.

**Prohibited:**
- Login screens, account creation, OAuth, API-key gating for core features.

**Verification:** No authentication code paths in the core application.

## C-05 — Offline Voice (Hard, P2)

**Rule:** Voice input/output is opt-in, offline, good quality, no cloud APIs.

**Prohibited:**
- ElevenLabs or any cloud TTS/STT for Ken's voice.
- Forcing voice; voice must be togglable off and default off.

**Verification:** TTS/STT work with network disabled; opt-in toggle present and defaults to off.

## C-06 — Multi-Language (Hard, P2)

**Rule:** All user-facing content externalized and translatable offline.

**Prohibited:**
- Hardcoded user-facing strings.
- Network-dependent translation.

**Verification:** i18n bundles ship with the app; ≥ 3 launch languages.

## C-07 — Anti-Degradation (Absolute)

**Rule:** Every change maintains or improves RAM, latency, accuracy, and constraint compliance.

**Prohibited:**
- Changes that increase baseline RAM, cold-start time, or diagnostic latency without a measured, accepted trade-off.
- Removing counters, fallbacks, or traceability.

**Verification:** Performance regression check before merge; counters in `MEMORY.md` must not regress.

## C-08 — No Cheating (Absolute)

**Rule:** No short-circuited diagnostics, fake confidence scores, or guessed fixes in place of real-data recall.

**Prohibited:**
- Hardcoded "confidence: 1.0" without evidence.
- Guessed fixes not traceable to `TRAINING_SOURCES.md`.
- Skipping the observe→plan→act→reflect→resolve loop for speed.

**Verification:** Every diagnostic fact cites a source; confidence scores derive from evidence, not constants.

## C-09 — Mandatory Workflow (Absolute)

**Rule:** Every change follows `WORKFLOW.md` exclusively.

**Prohibited:**
- Any other workflow, process, or shortcut superseding `WORKFLOW.md`.
- Changes made outside `WORKFLOW.md` Steps 0–9.

**Verification:** Every commit references the workflow steps followed.

## C-10 — Destructive Action Guardrail (Absolute)

**Rule:** Ken never formats, flashes, factory-resets, or overwrites firmware without explicit, logged user consent.

**Prohibited:**
- Silent destructive actions.
- Actions without a logged consent record.

**Verification:** Every destructive action requires a consent flag in `MEMORY.md`.

## C-11 — Internet-Sourced Data Only (Absolute)

**Rule:** Ken's training data, diagnostic facts, error codes, and architectural decisions come from real internet sources — never invented.

**Authorized channels:** AgentReach for Claude Code (YouTube transcripts, Reddit, technical blogs, GitHub, vendor docs).

**Prohibited:**
- Invented error codes, blink codes, or fix procedures.
- Synthetic training targets presented as real data.
- Any fact not traceable to a source ID in `TRAINING_SOURCES.md`.

**Verification:** `traceability_rate` ≥ 98%; zero unsourced facts in tested diagnostic output.

## Enforcement statement

These constraints apply to every AI agent, engineer, script, and automated process touching the `ken/` tree. A single violation invalidates the change. The constraints are versioned with the project and reviewed alongside `WORKFLOW.md` and `specs/REQUIRED_SPECS.md`.

Locked files (per `GOVERNANCE.md`) may not be edited by AI agents; changes require founder approval via the governance amendment process.
