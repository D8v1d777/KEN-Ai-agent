# TASK 015 — Machine-Readable Task Progress and Lifecycle Reporting

**Status:** Newly authored specification, 2026-12-30  
**Design approval:** Approved by the project operator on 2026-12-30  
**Implementation branch:** Existing local branch only: feat/ken-agentic-next-generation  
**Task packet location:** docs/qualification/task-015/ on main  
**Scope:** One real execution-to-consumer vertical slice; no dashboard or parallel logging system.

## Why this task exists

KEN must expose the actual lifecycle of a task through structured, machine-consumable progress events. A consumer must be able to distinguish running, waiting, blocked, succeeded, failed and cancelled execution without trusting natural-language claims from a model.

This packet establishes Task 015 going forward. The earlier assertion that a historical Task 015 was INCONCLUSIVE was not supported by verified source evidence. Do not repeat that status as fact. If the local feature branch contains an older Task 015 specification or implementation, preserve it and reconcile it during Stage 015-A before changing code.

## Read in this order

Read all seven documents from the fetched main commit. The launcher and execution prompt explain how to retrieve them using the existing local checkout without creating a second clone or permanent local copies.

1. TASK_015_README.md — task overview and boundaries.
2. TASK_015_SPEC.md — authoritative scope, contract and acceptance rules.
3. TASK_015_EXECUTION_PLAN.md — progressive engineering gates.
4. TASK_015_ACCEPTANCE_MATRIX.md — evidence required to pass each gate.
5. TASK_015_EXECUTION_PROMPT.md — full Claude Code execution instructions.
6. TASK_015_EVIDENCE_REPORT_TEMPLATE.md — final report format.
7. TASK_015_LAUNCHER_PROMPT.txt — short entry prompt.

## Main is packet storage

The seven Task 015 documents are stored on the repository's main branch under docs/qualification/task-015/. Do not ask the operator to download or manually copy them. Use the existing local KEN checkout and the single read-only packet-fetch procedure explicitly authorized in TASK_015_EXECUTION_PROMPT.md. Read files directly from FETCH_HEAD; do not create a second clone, staging directory or duplicate packet copy.

The operator authorization is limited to that one packet fetch. It does not authorize any other remote operation or any Git history/working-tree mutation.

## What a valid result proves

A PASS proves only that the specified task lifecycle reporting contract works through the tested KEN execution path and consumer, under the recorded environment. It does not prove general agent quality, diagnostic accuracy, full production readiness, or a successful RSI improvement cycle.

## Source basis and limitation

The packet was authored against public main commit 567aeffd523bf463ba8360e5f505a9214a09d0d7. The public main tree contains project contracts and Task 021 documents but does not expose the local feature-branch implementation needed to name runtime functions or source files. Therefore this task deliberately requires source discovery before any implementation. Exact local paths must come from the actual checkout, never from guesses.

Primary project constraints:
- AGENTS.md, E-04: distinct lifecycle state machines and explicit, validated, recorded transitions.
- docs/EVIDENCE_AND_VERIFICATION_STANDARD.md, §8: durable events with case identity, monotonic sequence, UTC timestamp, schema version and producer version.
- KEN_AUTONOMOUS_COMPLETION_MISSION.txt, §§3, 5.2 and 5.3: observable task/tool outcomes, truthful progress records, measured test results and evidence-backed gap analysis.
- CLAUDE.md: never invent test passes, observations, measurements or task outcomes; report exact commands and unresolved risks.

## The six gates

- 015-A — Local runtime forensics and baseline.
- 015-B — Contract definition and tests.
- 015-C — Event production from actual task execution.
- 015-D — Serialized interface, independent consumer and durability.
- 015-E — Failure, interruption and recovery integrity.
- 015-F — Full qualification and review.

A gate is not passed because documentation exists or code was written. See the acceptance matrix.

## Repository boundaries

Task documents are stored on main. Implementation and tests remain on the existing local feature branch. No branch switching, commits, merges, rebases, pushes, resets, cleanups, stashes or discards are authorized by this task. The single packet fetch described in TASK_015_EXECUTION_PROMPT.md is the only remote-read exception explicitly authorized by the operator.
