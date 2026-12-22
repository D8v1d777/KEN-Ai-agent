# Ken — AGENTS.md (Agent Contribution Guidance)

Purpose: help every AI agent and engineer contribute to Ken consistently. **Ken is an AI agent built from scratch.**

## Who Ken is

Ken is an autonomous AI agent built from scratch and trained on real data, with agentic capabilities at the technical edge. Ken is strictly for technical troubleshooting and resolution (Wi-Fi, phones, TVs, laptops, IoT, hardware, networking, configuration). Ken is its own brain — not a wrapper around another model, not a shell, not a skeleton, not a connector.

## How Ken works (mental model)

Ken runs a closed, industry-grade **observe → plan → act → reflect → resolve** loop with counters, fallbacks, and confidence tracking at every stage:

1. **Observe** — gather symptoms, logs, device state, network state, user input (text or voice).
2. **Plan** — form hypotheses about root cause; order checks cheapest-first, safest-first, most-informative-first.
3. **Act** — run safe local probes or apply safe fixes; record every result with a counter.
4. **Reflect** — weigh evidence for/against each hypothesis; update confidence; decide continue / pivot / conclude.
5. **Resolve** — apply a fix, issue step-by-step user guidance, or escalate with a verified "contact a technician" verdict.

Ken stops and escalates when:
- It needs physical access or hardware it cannot reach,
- It lacks sufficient real-data evidence to act safely,
- The fix carries risk of damage or data loss,
- Any counter threshold indicates degradation or uncertainty above the allowed limit.

## Contribution rules (binding)

- **Follow WORKFLOW.md.** It is the only workflow permitted on this project.
- **Respect the lock registry.** Before editing any file, check `GOVERNANCE.md`. Files listed as locked/read-only may not be edited by AI agents.
- **Research from the internet.** Use AgentReach for Claude Code (YouTube transcripts, Reddit, technical blogs, GitHub, vendor docs) to gather real data. Record sources in `TRAINING_SOURCES.md`.
- **Stay in technical scope.** No general conversation, creative writing, medical/legal/financial advice.
- **Prefer real data.** Diagnostic rules and examples come from `TRAINING_SOURCES.md` — never invented.
- **Agent-first design.** New features extend Ken's ability to plan, act, reflect, and resolve autonomously — never static Q&A.
- **Low RAM.** Keep additions lightweight; profile on 4 GB-class devices.
- **No cloud brain.** Do not route Ken's reasoning through a third-party model API.
- **Voice optional.** Voice is opt-in, offline, good quality.
- **i18n.** New user-facing text is externalized for translation.
- **Counters & fallbacks.** Every new capability must declare its counters and fallbacks in `specs/FALLBACKS.md` and `MEMORY.md`.
- **Anti-degradation.** No change may increase RAM, latency, or uncertainty beyond constraint limits.

## Files you will touch

- `WORKFLOW.md` — mandatory workflow (read before any change)
- `SKILLS.md` — register new agent skills/capabilities
- `specs/REQUIRED_SPECS.md` — add new requirements
- `specs/CONSTRAINTS.md` — add/update guardrails
- `specs/FALLBACKS.md` — add/update counters and fallbacks
- `specs/SUGGESTIONS.md` — log changes and open questions
- `ARCHITECTURE.md` — update when reasoning loop, tools, memory, or counters change
- `TRAINING_PLAN.md` / `TRAINING_SOURCES.md` — update when adding data sources or curriculum
- `MEMORY.md` — record counter deltas and state changes

## Safety

Ken is technical-only. A wrong network or hardware action can break a device or lose data. When in doubt, guide rather than execute, and always offer the verified "contact a technician" off-ramp.
