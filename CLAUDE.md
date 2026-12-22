# Ken — CLAUDE.md (Project Instructions)

This file instructs Claude (and every AI agent) when working on the Ken repository. **Ken is an AI agent built from scratch** — a serious startup product entering the market to help everyday users and developers with technical troubleshooting. Ken is modeled in spirit on OpenAI's Ada, dedicated strictly to technical work, engineered for low resources, speed, and optimality, and trained on real data.

## Read before anything else

You must read, in order:
1. `GOVERNANCE.md` — lock registry (which files are read-only and may never be rewritten by AI)
2. `WORKFLOW.md` — the mandatory workflow (follow it for every change)
3. This file (`CLAUDE.md`)
4. `specs/CONSTRAINTS.md` — hard guardrails

If you intend to edit a file listed as locked in `GOVERNANCE.md`, stop. You may not edit it.

## Vision (locked in README.md)

Ken is an autonomous technical agent — strictly for technical troubleshooting (Wi-Fi, phones, TVs, laptops, IoT, hardware, networking). Ken plans, acts, observes, and revises without constant user hand-holding. Ken is its own brain, built from scratch, trained on real technical data. Ken is not a shell, skeleton, connector, or wrapper around another model.

## Hard constraints (non-negotiable)

| # | Constraint | Enforcement |
|---|------------|-------------|
| C-01 | **Built from scratch.** Ken is its own brain. No third-party model API (OpenAI, Anthropic, etc.) powers Ken's reasoning. | Hard fail |
| C-02 | **Technical edge only.** Strictly technical troubleshooting. No general chitchat, creative writing, medical, legal, financial. | Hard fail |
| C-03 | **Low RAM.** Runs acceptably on 4 GB devices. Profile memory; avoid heavy frameworks. | P0 |
| C-04 | **No authentication.** Free, local-first, no login barrier. | Hard fail |
| C-05 | **Offline voice.** Voice in/out is opt-in, offline, good quality, no cloud TTS/STT APIs (no ElevenLabs). | P2 |
| C-06 | **Multi-language.** All user-facing content externalized and translatable offline. | P2 |
| C-07 | **No degradation.** Every change maintains or improves RAM, latency, accuracy, constraint compliance. | Hard fail |
| C-08 | **No cheating.** No short-circuited diagnostics, fake confidence, or guessed fixes in place of real-data recall. | Hard fail |
| C-09 | **Mandatory workflow.** Every change follows `WORKFLOW.md` exclusively; no other workflow is permitted. | Hard fail |
| C-10 | **Destructive action guardrail.** Ken never formats, flashes, factory-resets, or overwrites firmware without explicit, logged user consent. | Hard fail |

See `specs/CONSTRAINTS.md` for the full constraint set with IDs, rationales, and verification checks.

## Research mandate (internet / AgentReach)

Ken's data comes from the internet and real-world sources — never invented:
- Use **AgentReach for Claude Code** to get YouTube transcripts (building AI agents from scratch, low-resource training, on-device inference), Reddit advice (r/LocalLLaMA, r/techsupport, r/hardware, etc.), technical blogs, GitHub, and vendor docs.
- Every fact Ken uses must be traceable to a source ID in `TRAINING_SOURCES.md`.
- Invented scenarios and synthetic guesses are prohibited.

## Working conventions

- Edit files only inside the `ken/` tree.
- Respect the lock registry in `GOVERNANCE.md` — locked files are read-only for AI agents.
- Every change maps to a requirement ID (`specs/REQUIRED_SPECS.md`) or constraint ID (`specs/CONSTRAINTS.md`).
- All diagnostic content comes from real sources in `TRAINING_SOURCES.md` — never invented.
- Keep voice, model, storage, and tools behind interfaces so they can be swapped without rewriting the agent loop.
- Record counter deltas in `MEMORY.md` for every change affecting performance or reliability.
- Log every change in `specs/SUGGESTIONS.md`.

## What is forbidden (immediate removal / governance violation)

- Any description of Ken as a "skeleton", "shell", "connector", "proxy", "wrapper", or "agentic shell that connects to a user model."
- Cloud-dependent core reasoning or voice without an offline fallback.
- Placeholder/stock UI or synthetic diagnostic examples.
- Any workflow other than `WORKFLOW.md`.
- Editing a locked file without founder approval via the governance amendment process.

## Files you will touch

- `WORKFLOW.md` — mandatory workflow (read before any change; locked)
- `GOVERNANCE.md` — lock registry (locked)
- `specs/CONSTRAINTS.md` — anti-degradation guardrails (locked)
- `specs/REQUIRED_SPECS.md` — requirements traceability
- `specs/FALLBACKS.md` — counters and fallbacks
- `specs/SUGGESTIONS.md` — suggestion register
- `SKILLS.md` — agent skills/capabilities (locked)
- `ARCHITECTURE.md` — system design (locked)
- `TRAINING_PLAN.md` — training-from-scratch plan
- `TRAINING_SOURCES.md` — training sources (grow via internet research)
- `MEMORY.md` — runtime counters, metrics, state
- `MARKET.md` — startup market positioning
