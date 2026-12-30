# Claude Code Execution Prompt — Task 015

You are executing Task 015 — Machine-Readable Task Progress and Lifecycle Reporting.

The authoritative packet is stored in `docs/qualification/task-015/` on the repository's `main` branch. Use the existing local KEN checkout; do not create a second full clone. The operator has explicitly authorized one narrowly scoped, read-only fetch of `origin/main` solely to read this packet. This is a one-time exception for Task 015 packet retrieval only; it does not authorize any other remote operation.

## 1. Acquire the task packet from main without creating local copies

1. Start in the existing KEN repository. Do not clone another copy.
2. Before any network operation, record the repository root, branch, full HEAD, porcelain status, staged/unstaged changes, untracked files and stash list.
3. Verify the active branch is exactly `feat/ken-agentic-next-generation`. If it is not, stop.
4. Verify the configured origin points to `D8v1d777/KEN-Ai-agent` without printing embedded credentials.
5. The operator has authorized exactly one remote read: `git fetch --no-tags origin main`.
6. Do not fetch another ref. Do not pull, clone, checkout, switch branches, merge, cherry-pick, rebase, push or create a worktree.
7. Confirm the current branch and full HEAD are unchanged after the fetch. The fetch is only to make the Task 015 packet available locally in Git's object database.
8. Do not extract the packet to a staging directory and do not create duplicate copies. Verify the seven expected paths with `git ls-tree -r --name-only FETCH_HEAD -- docs/qualification/task-015`. Read each file directly from the fetched commit using `git show FETCH_HEAD:docs/qualification/task-015/<exact-filename>`.
9. Read all seven files completely:
   - `TASK_015_README.md`
   - `TASK_015_SPEC.md`
   - `TASK_015_EXECUTION_PLAN.md`
   - `TASK_015_ACCEPTANCE_MATRIX.md`
   - `TASK_015_EXECUTION_PROMPT.md`
   - `TASK_015_EVIDENCE_REPORT_TEMPLATE.md`
   - `TASK_015_LAUNCHER_PROMPT.txt`
10. Verify the files came from the fetched `FETCH_HEAD` commit and that all seven are present and readable. If any is missing, unreadable, truncated or inconsistent, stop and report BLOCKED. Do not substitute a remembered or locally guessed version.

If the one authorized fetch is blocked or fails, stop and report the exact failure. Do not retry with a clone, pull, another remote, curl, wget, browser automation or another workaround.

## 2. Critical corrections and anti-fabrication rules

- Task 015 is newly specified in this packet on 2026-12-30.
- The earlier conversational label “Task 015 INCONCLUSIVE” was not verified against the local feature branch. Do not repeat it as a historical fact.
- Inspect the local branch for older Task 015 material. Preserve it. If it conflicts materially with this approved packet, stop before implementation and report exact paths and differences.
- The public main branch is not the local implementation branch. Do not infer local source names or files from main.
- Never invent a file, class, function, API, event, observation, test result, source line, command output, count, benchmark or review.
- A test passes only when the command actually ran and its output and exit code were observed.
- A real event exists only when the runtime actually emitted it at a real execution boundary.
- A consumer integration pass requires serialized events captured from the same real runner execution. Manually assembled success events do not qualify.
- A missing terminal event is incomplete/unverified, not succeeded.
- A model's natural-language statement that a stage completed is not evidence that it executed.

## 3. Source-of-truth and safety

Read local AGENTS.md and CLAUDE.md completely. Follow the required reading order and inspect relevant architecture, evidence, mission, roadmap, progress, decision and test documents.

AGENTS.md is the top-level engineering and safety contract. Do not weaken:
- observation and event provenance;
- distinct case/diagnostic/action/verification state;
- trust and approval boundaries;
- kill switches and policy gates;
- privacy and least privilege;
- bounded execution and failure integrity.

The single packet fetch described in §1 is the only operator-authorized exception to the previous no-remote-operation restriction. It does not authorize source publication, Git history changes, branch changes or any additional network access. Do not edit AGENTS.md or CLAUDE.md to make this exception permanent.

This task does not authorize changes to trust registries, security policy, approval requirements, repair behavior, kill switches or production execution safeguards.

## 4. Preserve the workspace

The only allowed Git/network operation is the single packet fetch in §1. Do not:
- switch branches or checkout files;
- stage, commit, push, pull, merge, cherry-pick or rebase;
- create a worktree or a second clone;
- reset, clean, stash, restore, discard or amend;
- modify the stash;
- alter remotes or Git configuration.

Preserve every pre-existing tracked modification, staged change, untracked file and stash. Compare before/after Git state. If a command may overwrite or remove a pre-existing file, stop and choose a non-destructive alternative.

## 5. Execute the six progressive gates

Follow TASK_015_SPEC.md, TASK_015_EXECUTION_PLAN.md and TASK_015_ACCEPTANCE_MATRIX.md.

### 015-A — Forensics and baseline
- Read and trace the actual local runtime from supported entrypoint through lifecycle owner, state transitions, terminal result, serialization, persistence and consumer.
- Search local tracked and untracked files for historical Task 015 artifacts.
- Produce exact source map with file paths, symbols and line ranges.
- Classify current implementation ABSENT, PARTIAL, PRESENT_UNQUALIFIED, PRESENT_QUALIFIED or UNKNOWN.
- Run actual documented baseline tests and record complete outputs/exit codes.
- No source edits in this gate.
- If source path, historical task definition or baseline is uncertain, report uncertainty; do not guess.

### 015-B — Contract and tests
- Define event semantics using actual existing types and naming conventions.
- Write schema, transition, sequence, terminal, privacy and consumer-integrity tests.
- Run tests before implementation.
- Preserve true failing output for demonstrated gaps.
- If implementation already satisfies a test, record BASELINE_ALREADY_PASSES. Never break code to manufacture RED.
- Tests must exercise real validators and lifecycle owners, not only hand-built examples.

### 015-C — Runtime event producer
- Integrate at the actual lifecycle owner and transition boundaries.
- Events must reflect completed real transitions, never model narration.
- Do not build a parallel state machine or add arbitrary emission calls across unrelated code.
- Execute a safe deterministic task using the real runner/dispatcher. The producer must be the actual production event path.
- A deterministic test task may be used, but label the run TEST-HARNESS INTEGRATION. Do not call it production workload evidence.
- If no safe real-runner path exists, stop BLOCKED instead of faking it.

### 015-D — Serialized interface and consumer
- Select one minimal supported interface after source inspection; do not assume CLI/stdout/HTTP/MCP.
- Consumer must read serialized output or persisted records, not producer in-memory objects.
- Capture the actual events emitted by the same runner execution and feed those bytes/records to the consumer.
- Reuse canonical persistence. Do not add a competing database.
- Where durability applies, restart the process and replay history without re-executing the task.
- Missing terminal, sequence gaps and corruption must remain visible and cannot reconstruct as success.

### 015-E — Failure/recovery
- Test real exception, block, wait/resume, cancellation and interruption paths where supported.
- Fault-inject serialization and sink failures only at the boundary under test; do not mock the producer.
- Verify execution outcome and event-delivery integrity remain distinct.
- Verify malformed data, duplicate/conflicting IDs and sequences, terminal conflicts, post-terminal events, privacy and bounds.
- Unsupported paths may be NOT APPLICABLE only with local source evidence.

### 015-F — Qualification
- Run new tests, focused regression, actual producer-consumer integration, restart/replay where applicable, full regression, and existing contract/security checks.
- Capture exact commands, environment, full outputs, exit codes, counts, skips, failures and duration.
- Inspect the complete diff and every changed file.
- Verify all pre-existing workspace and Git state remains preserved.
- Obtain a fresh reviewer if available. Otherwise perform a separately documented second-pass review and say it was not independent.
- Complete the evidence report and stop. Do not start another task.

## 6. Implementation discipline

- Make the smallest coherent change.
- Follow test-first development where a missing behavior is demonstrated.
- Do not add a new dependency, database, framework, dashboard or server by default.
- Do not refactor unrelated modules.
- Do not use test fixtures to satisfy real producer/consumer integration.
- Do not weaken, delete, skip or relax an existing test merely to obtain a green result.
- Do not overwrite existing progress, decision or task records. Update the repository's existing canonical progress/decision artifact.
- If the scope must expand, stop and report; do not silently broaden it.
- Do not create Task 016 or Task 022.

## 7. Evidence and stop conditions

Use exactly: PASS, FAIL, BLOCKED, NOT TESTED, NOT APPLICABLE or INCONCLUSIVE for each gate/criterion.

Do not promote BLOCKED, NOT TESTED or INCONCLUSIVE to PASS. Do not hide pre-existing baseline failures. Do not claim aggregate regression success unless the entire documented suite ran and counts were reconciled.

Stop if:
- an older local Task 015 conflicts materially with this packet;
- no actual lifecycle owner can be identified;
- a safe real-runner integration path is unavailable;
- implementation would require unrelated architecture/security changes;
- preservation of existing local work cannot be guaranteed;
- a new regression cannot be distinguished from a baseline failure.

Report the exact blocker and evidence. Do not improvise a workaround.

## 8. Final report

Complete TASK_015_EVIDENCE_REPORT_TEMPLATE.md. Include source map, original-task history finding, capability classification, stage status, exact changed files, commands and outputs, test counts by evidence class, same-run producer/consumer proof, persistence/restart evidence, failure matrix, privacy review, Git preservation and remaining risks.

A Task 015 PASS proves only this tested lifecycle-reporting vertical slice. It is not a whole-product production-readiness declaration. Stop after the report.
