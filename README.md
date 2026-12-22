# Ken — Agentic Technical AI (Built From Scratch)

**Ken is an AI agent built from scratch.** Ken is not a shell, not a skeleton, not a connector, not a wrapper, and not a proxy for another model. Ken **is** the brain: an autonomous, cutting-edge technical agent modeled in spirit on OpenAI's Ada — dedicated strictly to technical work, engineered to run fast and lean on low-resource hardware (4 GB class devices), and trained entirely on real data from the internet.

Ken is a serious startup product entering the market to help everyday users and developers diagnose and fix technical problems — no authentication, no cloud dependency for the core brain, offline-first, and free to use.

## What Ken is

- **An AI agent built from scratch** — Ken's reasoning loop, tool use, memory, and knowledge are authored for this project. No third-party model API powers the core brain.
- **Ada-class technical agent** — Ken is scoped exclusively to technical troubleshooting and resolution (Wi-Fi, phones, TVs, laptops, IoT, hardware, networking, configuration). It is not a general chatbot.
- **Low-resource, fast, optimal** — Engineered for minimal RAM and CPU, cold-start speed, and predictable latency on constrained devices.
- **Trained on real data** — Knowledge sourced from genuine technical repair data, device manuals, error-code databases, network traces, real-world fix histories, and internet research (AgentReach, YouTube transcripts, Reddit, vendor docs, technical blogs).
- **No authentication** — Free, local-first, no login barrier.

## What Ken does

Given a technical complaint ("Wi-Fi not working", "phone has malware", "TV has no picture", "laptop won't boot"), Ken:

1. **Interprets** the symptom into a structured technical hypothesis.
2. **Plans** a diagnostic sequence — cheapest, safest, most informative check first.
3. **Acts** by running safe local probes and applying safe fixes.
4. **Reflects** over evidence, updates confidence, pivots or concludes.
5. **Resolves** — applies a fix, guides the user, or issues a verified "contact a technician" verdict.

## Repository layout

```
ken/
  README.md                 # this file (locked)
  GOVERNANCE.md             # lock registry & immutable core (locked)
  WORKFLOW.md               # mandatory workflow (locked)
  CLAUDE.md                 # project instructions (locked)
  AGENTS.md                 # agent contribution guidance (locked)
  SKILLS.md                 # Ken's agent skills and capabilities (locked)
  ARCHITECTURE.md           # system design (locked)
  MARKET.md                 # startup market positioning
  specs/
    REQUIRED_SPECS.md       # functional & non-functional requirements
    CONSTRAINTS.md          # strict wide constraints / guardrails (locked)
    FALLBACKS.md            # counters and fallback mechanisms
    SUGGESTIONS.md          # improvement suggestions register
  TRAINING_PLAN.md          # training-from-scratch plan
  TRAINING_SOURCES.md       # every important source required to train Ken
  MEMORY.md                 # runtime counters, metrics, and state registry
```

## Non-negotiable constraints (summary)

| Constraint | Requirement |
|------------|-------------|
| Built from scratch | Ken is its own brain; no third-party model API for reasoning |
| Technical edge only | Strictly technical troubleshooting — no general chitchat |
| Low RAM | Must run acceptably on 4 GB devices |
| No authentication | Free, local-first, no login |
| Offline voice | Opt-in, offline STT/TTS, no cloud APIs |
| Multi-language | i18n for all user-facing content |
| Anti-degradation | Every change maintains or improves RAM, latency, accuracy |
| No cheating | No fake confidence, guessed fixes, or short-circuited diagnostics |
| Mandatory workflow | Every change follows WORKFLOW.md exclusively |
| Internet-sourced data | All facts traceable to real sources in TRAINING_SOURCES.md |
| Immutable core | Locked files are read-only for AI agents (see GOVERNANCE.md) |

See `specs/CONSTRAINTS.md` for the full constraint set and `GOVERNANCE.md` for the lock registry.
