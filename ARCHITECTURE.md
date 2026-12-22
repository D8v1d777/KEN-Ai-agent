# Ken — System Architecture (Industry Grade)

System design for Ken, **an AI agent built from scratch** — a cutting-edge technical agent modeled in spirit on OpenAI's Ada, dedicated strictly to technical work, engineered for low resources, speed, and optimality, trained on real data.

## Design principle

Ken is its own brain — an autonomous agent, not a shell, skeleton, connector, or wrapper. Ken runs a closed **observe → plan → act → reflect → resolve** loop with counters, fallbacks, confidence tracking, and source traceability at every stage. The architecture is optimized for 4 GB devices: minimal baseline RAM, on-demand loading of heavy components, and offline-first operation.

Ken's constitution (vision, workflow, constraints, skills, architecture) is locked per `GOVERNANCE.md` — AI agents may not rewrite these files.

## Layered architecture

```
┌─────────────────────────────────────────────────────────┐
│  Interface Layer (UI / Voice / CLI)                     │
│  • Simple Assistant-style UI (Google Assistant–level)   │
│  • i18n string bundles (offline, ≥3 launch languages)   │
│  • Voice opt-in toggle (STT/TTS, offline, defaults off) │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│  Agent Orchestration Layer                              │
│  • Observe → Plan → Act → Reflect → Resolve loop        │
│  • Hypothesis manager (confidence-weighted set)         │
│  • Counter & fallback engine (F-01…F-09)                │
│  • Deterministic safety guardrails (C-01…C-10)          │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│  Agent Skills (built from scratch)                      │
│  • T1 Symptom Interpretation                            │
│  • T2 Diagnostic Planning                               │
│  • T3 Local Execution (safe probes)                     │
│  • T4 Evidence Reasoning & Reflection                   │
│  • T5 Resolution & Guidance                             │
│  • T6 Real-Data Recall (source-traceable)               │
│  • V1/V2 Voice (opt-in, offline)                        │
│  • L1 Multi-Language                                    │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│  Tool Set (safe local probes, allowlisted)              │
│  • ping, port scan, Wi-Fi/adapter status                │
│  • log tail, battery/charger state, storage usage       │
│  • LED/blink-code interpretation                        │
│  • Never destructive without explicit logged consent    │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│  Real-Data Knowledge Base                               │
│  • Error codes, blink codes, known issues               │
│  • Repair histories, fix success rates                  │
│  • Device specs, firmware versions                      │
│  • Every fact traceable to TRAINING_SOURCES.md          │
└─────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────┐
│  Local Storage & Memory                                 │
│  • Session history, settings, i18n bundles              │
│  • MEMORY.md counters and case records                  │
│  • SQLite / Hive for structured local state             │
└─────────────────────────────────────────────────────────┘
```

## Component responsibilities

### Interface Layer
Thin, simple UI. Accepts text (and optional voice via opt-in STT). Renders Ken's guidance, fix steps, or escalation verdict. All strings externalized to i18n bundles. Defaults to text-only; voice off.

### Agent Orchestration Layer
Owns the loop state. For each case:
1. Receives symptom input.
2. Invokes T1 to structure the symptom.
3. Invokes T2 to produce a diagnostic plan + hypothesis set.
4. Repeatedly: invokes T3 for the next cheapest-safe check, T4 to weigh evidence and update confidence, decides continue/pivot/conclude.
5. Invokes T5 to resolve or escalate.
6. Writes counters and case record to `MEMORY.md`.

### Agent Skills
Each skill (T1–T6, V1/V2, L1) is independently versioned, declares its counters and fallbacks (see `specs/FALLBACKS.md`), and depends only on real-data sources (`TRAINING_SOURCES.md`).

### Tool Set
Allowlisted, non-destructive local probes. Every probe execution is logged. Destructive actions require explicit, logged user consent (C-10).

### Real-Data Knowledge Base
Source-traceable technical data. Loaded lazily to keep baseline RAM low. Fuzzy search index bounded by NF-04.

### Local Storage & Memory
SQLite/Hive for structured state. `MEMORY.md` holds runtime counters and per-case records for audit (NF-09, C-07).

## Data flow (one diagnostic turn)

1. **Input** — user states a problem (text or opt-in voice).
2. **T1** — symptom → structured hypothesis set + domain + severity.
3. **T2** — ordered diagnostic plan (cheapest-first, safest-first, most-informative-first).
4. **Loop** — T3 probe → T4 evidence weighing → confidence update → continue / pivot / conclude.
5. **T5** — apply safe fix, emit user guidance, or issue verified "contact a technician" verdict with rationale.
6. **Record** — counters and case record written to `MEMORY.md`; traceability sources cited.

## RAM and performance targets (NF-04 / NF-05)

| Component | Target |
|-----------|--------|
| Baseline shell (no model/voice) | < 120 MB RAM |
| Cold start | < 3 s on target hardware |
| Diagnostic turn (median) | < 30 s |
| Model load (on demand) | ≤ 400 MB–1 GB for quantized 1–3B model |
| Voice load (on demand, opt-in) | ≤ 60 MB |

Heavy components (model, voice, large indexes) load on demand and unload when idle. Ken never preloads a model at startup.

## Constraint enforcement points

- **C-01 (built from scratch):** enforced at the orchestration layer — no third-party model API call is permitted in the reasoning path.
- **C-02 (technical edge):** enforced at the interface and T1 — out-of-scope inputs are refused.
- **C-03 (low RAM):** enforced via memory budgets recorded in `MEMORY.md`; on-demand loading.
- **C-07/C-08 (anti-degradation / no cheating):** enforced via counter audits and source-traceability checks (`traceability_rate` ≥ 98%).
