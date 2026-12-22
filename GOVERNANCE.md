# Ken — Governance & Immutable Core (READ-ONLY LOCK)

**This file is part of Ken's immutable core.** It defines which project files are locked (read-only) and may never be rewritten, edited, or deleted by any AI agent, engineer, or automated process without a formal governance change approved through this document.

Ken is an AI agent built from scratch — a serious, ambitious startup product entering the market to help everyday users and developers with technical troubleshooting. These governance rules exist so no AI working on Ken can cheat, degrade, weaken, or silently rewrite the project's constitution.

---

## 1. Immutable Core (LOCKED — Read-Only)

The following files are **locked**. They are read-only for all AI agents and contributors. No AI agent may edit, overwrite, append to, or delete them. They may only be changed through a formal governance amendment (Section 4).

| File | Lock Reason |
|------|-------------|
| `GOVERNANCE.md` | The lock registry itself — must be immutable to remain enforceable |
| `WORKFLOW.md` | The mandatory development workflow — the only process permitted on Ken |
| `CONSTRAINTS.md` | Hard guardrails (anti-degradation, anti-cheat, built-from-scratch) |
| `CLAUDE.md` | Project instructions binding every AI agent working on Ken |
| `README.md` | Project vision and public identity |
| `AGENTS.md` | Agent contribution rules and mental model |
| `SKILLS.md` | Ken's agent capability definitions |
| `ARCHITECTURE.md` | System design and component boundaries |

**Lock enforcement:**
- These files are set to **read-only at the filesystem level** (`chmod 444` / `chmod 555` where supported).
- Any AI agent must check this registry **before** editing any file. If a file appears above, the agent must refuse to edit it.
- Violating this lock is a hard governance violation and invalidates the change.

---

## 2. Evolvable Files (Editable)

The following files are intentionally open for evolution as the product grows:

- `specs/REQUIRED_SPECS.md` — requirements (grow with the product)
- `specs/FALLBACKS.md` — counters and fallbacks (extend as skills grow)
- `specs/SUGGESTIONS.md` — suggestion register (active log)
- `TRAINING_PLAN.md` — training curriculum (iterates with data)
- `TRAINING_SOURCES.md` — training sources (grows as new real sources are found via internet research)
- `MEMORY.md` — runtime counters and case records (written by Ken at runtime)
- `MARKET.md` — startup market positioning (iterates with market feedback)

Even these files may not violate any rule in `CONSTRAINTS.md` or bypass `WORKFLOW.md`.

---

## 3. Guardrails That Protect, Not Restrict

These guardrails exist to prevent AI agents from cheating you, not to block legitimate engineering:

| Guardrail | What it prevents | What it still allows |
|-----------|------------------|----------------------|
| Immutable core (Section 1) | Silent rewrites of vision, workflow, or constraints | Building features, code, training data, specs |
| No third-party model API for Ken's brain (C-01) | Replacing Ken with an OpenAI/Anthropic wrapper | Using internet/AgentReach for research and ideas only |
| Technical edge only (C-02) | Ken becoming a general chatbot | Deep technical troubleshooting across all device domains |
| Anti-degradation (C-07) | RAM/latency/accuracy regressions | Performance improvements and optimizations |
| No cheating (C-08) | Fake confidence, guessed fixes, skipped loops | Real-data diagnosis with source citations |
| Mandatory workflow (C-09) | Ad-hoc changes outside process | Any change that follows WORKFLOW.md Steps 1–8 |

**The guardrails lock the constitution, not the codebase.** You and your team can still build freely — just not by rewriting Ken's founding rules in secret.

---

## 4. Governance Amendment Process (How to Change a Locked File)

If a locked file genuinely needs to change:

1. **Propose** the amendment in `specs/SUGGESTIONS.md` with status `proposed`, rationale, and which locked file is affected.
2. **Review** the proposal against every constraint in `CONSTRAINTS.md`.
3. **Approve** only by you (the founder) — no AI agent may self-approve a governance amendment.
4. **Execute** the change, then relock the file at the filesystem level.
5. **Record** the amendment in `GOVERNANCE.md` with date, author, and reason.

No amendment may remove the "built from scratch" principle or the technical-edge-only scope.

---

## 5. Internet & AgentReach Research Mandate

Ken is trained on real data and built from real-world knowledge. The internet — not invented scenarios — is Ken's source of truth for training data, architecture ideas, and best practices.

**Authorized research channels (via AgentReach for Claude Code and direct browsing):**
- **YouTube:** Transcripts of videos on building AI agents from scratch, low-resource LLM training, on-device inference, agent architectures, RAG, and technical troubleshooting systems.
- **Reddit:** r/LocalLLaMA, r/MachineLearning, r/SelfHosted, r/techsupport, r/hardware, r/android, r/windows, r/linux, r/IoT, r/VoiceAI, r/LanguageTechnology — real user problems, repair advice, and deployment experiences.
- **GitHub / technical blogs:** Open-source agent frameworks, llama.cpp, Piper TTS, Vosk STT, Whisper.cpp, small language model training guides.
- **Vendor documentation:** Manufacturer support pages, error-code databases, service manuals, firmware release notes.

**Rule:** Every training fact, error code, diagnostic rule, or architectural decision must be traceable to a real internet source recorded in `TRAINING_SOURCES.md`. Invented scenarios and synthetic guesses are prohibited (C-08).

---

## 6. Startup Positioning (Locked Intent)

Ken is a serious startup product:
- **Target market:** Everyday users living alone with limited tech experience, plus developers who need a local, private, no-auth technical agent.
- **Differentiator:** Built-from-scratch agentic technical AI, offline-first, low-RAM (4 GB devices), no authentication, no cloud dependency for the core brain, Ada-class technical focus.
- **Business model:** Free to use (no auth), service-oriented, not money-hungry — consistent with the original vision.

This positioning is locked in `README.md` and may not be diluted without a governance amendment.

---

## 7. Governance Amendments (Record)

| Date | Author | Approved by | Locked file affected | Reason |
|------|--------|-------------|----------------------|--------|
| 2026-12-22 | Founder | Founder | `ARCHITECTURE.md`, `SKILLS.md` | Constitution already describes the implemented build (T1–T6 skills, V1/V2 voice, L1 i18n, agent observe→plan→act→reflect→resolve orchestration layer, knowledge base, tools, interface). No content change required; implementation matches locked docs. Implementation files: `core/agent.py`, `core/config.py`, `storage/memory.py`, `skills/t1_symptom.py`–`t6_recall.py`, `skills/v1_stt.py`, `skills/v2_tts.py`, `skills/l1_i18n.py`, `knowledge/kb.py`, `interface/cli_ui.py`, `tools/probes.py`, `tests/test_constraints.py` (31/31 constraint tests pass). |

---

**End of governance. Any AI agent working on Ken: read GOVERNANCE.md, WORKFLOW.md, and CONSTRAINTS.md before touching any code.**
