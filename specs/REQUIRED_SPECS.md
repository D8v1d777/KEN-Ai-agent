# Ken — Required Specifications (Industry Grade)

Functional and non-functional requirements for Ken, **an AI agent built from scratch** — a cutting-edge technical agent modeled in spirit on OpenAI's Ada, dedicated strictly to technical work, engineered for low resources, speed, and optimality, trained on real data.

## Scope (in / out)

**In scope:** Technical troubleshooting and resolution for consumer and small-office devices — Wi-Fi, phones/smartphones, TVs/monitors, laptops, IoT devices, home networking, peripherals, power/charging, display, audio, firmware/configuration.

**Out of scope:** General chat, creative writing, non-technical advice, medical/legal/financial, automated physical repair without user involvement, any non-technical task.

## Functional requirements

| ID | Requirement | Priority | Verification |
|----|-------------|----------|--------------|
| FR-01 | Ken accepts a user's technical complaint in free text (and optionally voice). | P0 | Input accepts text + optional offline STT |
| FR-02 | Ken interprets the symptom into a structured technical hypothesis with domain, device type, severity. | P0 | Structured output schema; confidence score |
| FR-03 | Ken plans and executes safe local diagnostic checks autonomously (observe→plan→act→reflect→resolve). | P0 | Loop completes without user hand-holding |
| FR-04 | Ken revises its hypothesis as evidence comes in; tracks confidence; pivots or concludes. | P0 | Confidence deltas logged per case |
| FR-05 | Ken applies a safe fix or gives step-by-step user guidance to resolve. | P0 | Fix applied or guidance emitted per case |
| FR-06 | Ken issues a verified "contact a technician" verdict when it cannot safely resolve remotely. | P0 | Escalation path with rationale per case |
| FR-07 | Ken recalls real technical data (error codes, blink codes, known issues) from its trained knowledge base; every fact traceable to `TRAINING_SOURCES.md`. | P1 | Traceability rate ≥ 98% |
| FR-08 | Ken supports opt-in offline voice input and output (good quality, no cloud API). | P2 | STT/TTS work offline; opt-in toggle |
| FR-09 | Ken UI and content are available in multiple languages (i18n), offline bundles. | P2 | ≥ 3 launch languages; no network for i18n |
| FR-10 | Ken runs without authentication and without a user account. | P0 | No login screen; no account creation |
| FR-11 | Ken maintains per-case counters and fallbacks; logs every diagnostic turn in `MEMORY.md` format. | P0 | Counters increment; fallbacks recorded |
| FR-12 | Ken degrades gracefully: if any skill/fallback fails, diagnosis continues via the next safe path or escalates. | P0 | Fault-injection test passes |

## Non-functional requirements

| ID | Requirement | Target | Class |
|----|-------------|--------|-------|
| NF-01 | **Built from scratch, own brain.** Ken's reasoning agent is authored for this project; no third-party model API as the core brain. | Hard | Constraint |
| NF-02 | **Trained on real data.** Knowledge sourced from real repair data, manuals, error codes, fix histories — never invented. | Hard | Constraint |
| NF-03 | **Technical edge only.** Strictly technical troubleshooting, like OpenAI's Ada (technical-only). | Hard | Constraint |
| NF-04 | **Low RAM.** Runs acceptably on 4 GB devices; baseline shell < 120 MB RAM; model loaded on demand only. | P0 | Constraint |
| NF-05 | **Fast, optimal.** Cold start < 3 s on target hardware; diagnostic turn median < 30 s. | P0 | Performance |
| NF-06 | **No authentication.** Free, local-first, no login barrier. | Hard | Constraint |
| NF-07 | **Offline voice.** Voice in/out works without network; no ElevenLabs or cloud TTS/STT. | P2 | Constraint |
| NF-08 | **Multi-language.** All user-facing content externalized and translatable offline. | P2 | Constraint |
| NF-09 | **Anti-degradation.** Every change maintains or improves RAM, latency, accuracy, and constraint compliance; regressions rolled back. | Hard | Constraint |
| NF-10 | **No cheating.** No short-circuited diagnostics, fake confidence scores, or guessed fixes in place of real-data recall. | Hard | Constraint |
| NF-11 | **Mandatory workflow.** Every change follows `WORKFLOW.md` exclusively; no other workflow is permitted. | Hard | Constraint |

## Agentic behavior requirements

- Ken must drive its own observe → plan → act → reflect → resolve loop; never a static decision tree.
- Ken must explain, in plain language, what it checked, what evidence it weighed, and why it concluded (fix vs. technician).
- Ken must never perform destructive actions (format, flash, factory reset, firmware write) without explicit, logged user consent.
- Ken must report uncertainty honestly; when real-data evidence is insufficient, Ken says so and offers the verified escalation path.

## Success criteria

- Resolves or correctly escalates a representative set of common technical complaints (Wi-Fi, no display, phone won't charge, TV no signal, laptop won't boot).
- Stays within RAM budget on a 4 GB-class device.
- Works end-to-end with no login and no network (except optional remote diagnostics).
- All diagnostic facts traceable to sources in `TRAINING_SOURCES.md`.
