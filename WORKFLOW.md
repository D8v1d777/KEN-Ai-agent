# Ken — THE Mandatory Workflow (Industry Grade, Startup-Ready)

**This workflow is mandatory for every AI agent, engineer, or contributor working on the Ken project.** Ken is an AI agent built from scratch — a serious startup product entering the market to help everyday users and developers with technical troubleshooting. Deviating from this workflow is not permitted. No code, skill, spec, architecture, training plan, source list, or market decision is added, changed, or removed outside this workflow.

## Core principle

Ken is built from scratch — its reasoning loop, model, tools, memory, and training data are authored for this project. Nothing about Ken is a wrapper, shell, skeleton, connector, or proxy for another model. Every change must preserve and strengthen that fact.

Ken's knowledge comes from the internet and real-world data — not invented scenarios. AgentReach for Claude Code, YouTube transcripts, Reddit, technical blogs, vendor documentation, and open-source repositories are authorized research channels. Every fact Ken uses must be traceable to a real source in `TRAINING_SOURCES.md`.

## The workflow (always, in order)

### Step 0 — Check the lock registry (GOVERNANCE.md)
Before touching any file, read `GOVERNANCE.md` and check the **Immutable Core (LOCKED)** registry:
- If the file you intend to edit is listed as locked/read-only, **stop**. You may not edit it.
- If you believe a locked file must change, follow the Governance Amendment Process in `GOVERNANCE.md` Section 4 and obtain founder approval first. No AI agent may self-approve.
- If the file is in the **Evolvable Files** list, proceed.

This step is non-negotiable. It prevents AI agents from silently rewriting Ken's constitution.

### Step 1 — Read the living docs before touching anything
Read (in order):
1. `README.md` — project vision and startup positioning
2. `GOVERNANCE.md` — lock registry and governance rules
3. `WORKFLOW.md` — this file
4. `CONSTRAINTS.md` — anti-degradation, anti-cheat guardrails
5. `REQUIRED_SPECS.md` — requirements traceability
6. `ARCHITECTURE.md` — system design
7. The specific file you intend to change

If any two documents contradict, stop and reconcile them before proceeding.

### Step 2 — Research from the internet first (AgentReach mandate)
Before writing any diagnostic rule, architectural decision, or training fact, research it online:
- Use **AgentReach for Claude Code** to pull YouTube video transcripts on building AI agents from scratch, low-resource LLM training, on-device inference, and agent architectures.
- Search **Reddit** (r/LocalLLaMA, r/MachineLearning, r/techsupport, r/hardware, r/android, r/windows, r/linux, r/IoT, r/VoiceAI) for real user problems, repair advice, and deployment experiences.
- Search **technical blogs, GitHub, vendor documentation, and open-source repositories** for llama.cpp, Piper TTS, Vosk STT, Whisper.cpp, small language model training, and error-code references.
- Record every source used in `TRAINING_SOURCES.md` with a source ID.

Never invent a scenario, error code, or fix. The internet is your place for information and data.

### Step 3 — Propose against a spec
Every change must map to a requirement ID in `specs/REQUIRED_SPECS.md` (e.g., FR-03, NF-04) or a constraint ID in `specs/CONSTRAINTS.md`. If it maps to neither, it does not belong in Ken.

### Step 4 — Check counters and fallbacks
Before implementing, consult `specs/FALLBACKS.md` and `MEMORY.md`:
- Which counter does this change affect?
- Does it introduce a new failure mode requiring a fallback?
- Does any fallback need to be added, updated, or retired?

Record counter deltas in `MEMORY.md` as part of the change.

### Step 5 — Implement with real data only
All diagnostic rules, error codes, and examples must come from real technical sources listed in `TRAINING_SOURCES.md` (researched via Step 2). Invented scenarios, synthetic guesses, and placeholder content are prohibited.

### Step 6 — Verify against constraints
Run the change through every rule in `specs/CONSTRAINTS.md`. If any constraint is at risk, the change is rejected or rewritten until it passes.

### Step 7 — Update the suggestion register
Log the change (and any open questions) in `specs/SUGGESTIONS.md` with status `proposed`, `accepted`, or `declined`.

### Step 8 — Update downstream docs
If the change affects reasoning, tools, memory, or training, update `ARCHITECTURE.md`, `SKILLS.md`, `TRAINING_PLAN.md`, and `TRAINING_SOURCES.md` in the same commit.

### Step 9 — Re-read and sign off
Re-read `README.md`, `WORKFLOW.md`, `GOVERNANCE.md`, and `specs/CONSTRAINTS.md` after the change. Confirm nothing contradicts "Ken is an AI agent built from scratch."

## Rules that cannot be broken

1. **No third-party model API for Ken's brain.** Ken reasons with its own built-from-scratch model/agent. External models may be referenced only as comparison baselines, never as the core engine.
2. **No skeleton/shell language.** Any document, comment, or code describing Ken as a "skeleton", "shell", "connector", "proxy", or "wrapper" must be removed immediately.
3. **Technical scope only.** Ken never handles general conversation, creative writing, medical, legal, or financial advice.
4. **No cloud dependency.** Offline-first. Voice, TTS, STT, and reasoning must work without network. Cloud fallbacks are prohibited for the core brain.
5. **No degradation.** Every change must maintain or improve RAM, latency, accuracy, and constraint compliance. Regressions are rolled back.
6. **No cheating.** Short-circuited diagnostic logic, fake confidence scores, or guessed fixes in place of real-data recall are prohibited.
7. **Workflow is exclusive.** Any AI working on Ken uses only this workflow. No other workflow supersedes it.
8. **Lock registry is absolute.** Locked files in `GOVERNANCE.md` may not be edited by any AI agent.

## Who enforces this

Every AI agent, every engineer, every script, and every automated process touching the `ken/` tree is bound by this workflow. The workflow itself is versioned with the project; changes to `WORKFLOW.md` require the same rigor as a spec change and are subject to the lock registry.
