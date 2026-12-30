# TASK 015 — Machine-Readable Task Progress and Lifecycle Reporting

**Task type:** Discovery-gated implementation and end-to-end qualification  
**Specification status:** Newly authored; approved 2026-12-30  
**Target implementation branch:** Existing local feat/ken-agentic-next-generation branch only; verify before work  
**Packet publication branch:** main  
**Predecessors:** Must be reconciled against the actual local task ledger during Stage 015-A; do not infer predecessor status from this document  
**Primary deliverable:** A real KEN execution produces structured progress/lifecycle events that a separate consumer can parse and use to reconstruct the run accurately.

---

## 0. Historical accuracy and authority

This specification establishes Task 015 as a new, approved task definition on 2026-12-30. It does not claim that an earlier Task 015 artifact existed.

The earlier conversation described Task 015 as INCONCLUSIVE because a machine-readable progress protocol was allegedly absent. That conclusion was not independently verified against the local feature branch and must be treated as unsupported. During Stage 015-A, inspect the local checkout for prior Task 015 specifications, task ledgers, progress reports and any progress protocol. Preserve them. If a conflicting original Task 015 definition is found, stop before implementation and report the exact paths and conflict for reconciliation. Do not silently overwrite or relabel historical records.

The public repository packet was authored against main commit 567aeffd523bf463ba8360e5f505a9214a09d0d7. The local feature branch is not visible in the public main tree. All implementation-specific names and paths must therefore be discovered locally.

### Authority order

1. Local AGENTS.md is the top-level engineering and safety contract.
2. Local CLAUDE.md is supplemental and cannot weaken AGENTS.md.
3. This TASK_015_SPEC.md defines this task's scope.
4. TASK_015_ACCEPTANCE_MATRIX.md defines evidence and gate status.
5. TASK_015_EXECUTION_PLAN.md defines the progressive work sequence.
6. TASK_015_EXECUTION_PROMPT.md is an execution aid, not a source of permission beyond this task.
7. Stricter applicable safety, project or user constraints prevail.

The architecture, mission and evidence documents are requirements, not proof that a capability is implemented.

---

## 1. Objective

Make KEN expose the actual lifecycle of a task through a typed, ordered, versioned, machine-consumable event protocol. A consumer must be able to reconstruct what actually happened in a run and must not infer success from a model response, a function returning, an empty event stream, an exit code alone, or a progress percentage.

The work is one end-to-end vertical slice through the existing KEN architecture:
1. trace the real task execution path;
2. identify the actual lifecycle owner and event/output/persistence boundaries;
3. define or reconcile a structured event contract;
4. emit events from real execution boundaries;
5. expose serialized events through one supported KEN interface;
6. have a separate consumer reconstruct the run;
7. preserve truthful incomplete/failure semantics across errors and interruption;
8. qualify the result with source, test and runtime evidence.

If the local implementation already satisfies a requirement, prove it and preserve it. If it partially satisfies the requirement, change only the demonstrated gap. If it is absent, implement the smallest design that fits the existing architecture. No work is justified merely to make Task 015 look substantial.

## 2. Goals

- Provide stable task and run identity.
- Emit structured lifecycle events from actual execution boundaries.
- Preserve ordering within each run.
- Validate legal state transitions.
- Distinguish task execution outcome from event-delivery/persistence outcome.
- Provide a serialized interface and a consumer independent of the producer's in-memory objects.
- Preserve incomplete, blocked, failed and cancelled outcomes without success laundering.
- Use existing durable event or task storage when suitable; do not create a competing progress database.
- Make event payloads bounded, versioned, privacy-minimized and testable.
- Provide a reproducible end-to-end verification path that executes the actual runner and consumes events it actually emitted.

## 3. Non-goals

- No dashboard, GUI, web server, browser UI, progress animation or decorative terminal renderer.
- No second task orchestration framework, generic event bus, plugin framework or unrelated logging rewrite.
- No new database or parallel progress store unless Stage 015-A proves the current canonical persistence path cannot meet a required durability constraint and a narrowly scoped design is documented before implementation.
- No arbitrary autonomous task planner, new agent capability, diagnostic feature or RSI capability.
- No changes to trust registry, authorization, approval, kill-switch, policy, repair or production execution safeguards.
- No external network, cloud telemetry, provider service or paid dependency.
- No percentage progress unless the runtime has a real, deterministic denominator and measures completed units. Model-estimated percentages are prohibited.
- No whole-product production-readiness or diagnostic-accuracy claims.

## 4. Source-grounded project requirements

The following repository contracts motivate the task:

### 4.1 Explicit state machines

AGENTS.md, E-04, requires case, diagnostic, action and verification state to remain distinct. Transitions must be explicit, validated and recorded as events. This task adds task-run lifecycle reporting without collapsing those existing state machines into one status.

### 4.2 Durable, ordered events

docs/EVIDENCE_AND_VERIFICATION_STANDARD.md, §8, requires durable event history. Its examples include case creation, observations, hypotheses, plans, actions, verification and case conclusion. Each event includes case ID, monotonic sequence, UTC timestamp, schema version and producer version. Transactions must prevent partial writes from creating misleading states.

Task-run identifiers and event metadata must be added in a way that fits existing schema and storage conventions. Do not replace existing case/event identity.

### 4.3 Observable execution and truthful progress

KEN_AUTONOMOUS_COMPLETION_MISSION.txt, §3, requires observations of environment and task/tool outcomes, observable task execution, detection of partial/degraded/failed operations and truthful audit history. Sections 5.2–5.3 require real command outputs, test counts, failures, skips, environmental caveats and an evidence-backed gap register.

### 4.4 Evidence discipline

CLAUDE.md and AGENTS.md prohibit invented telemetry, test results and outcomes. Code-writing, import success, a mocked test or a simulator score alone cannot establish task completion.

These requirements are constraints; the local runtime must be inspected to establish what exists.

---

## 5. Stage 015-A — Local runtime forensics and baseline

This is a mandatory read-only discovery gate. Do not implement before it passes.

### 5.1 Preserve repository state

Record and include in the report:
- exact repository root;
- current branch and full HEAD;
- porcelain and full Git status;
- staged and unstaged tracked changes;
- untracked and relevant ignored files;
- stash list;
- configured remotes, without exposing credentials;
- whether the branch and working tree match the reported baseline.

Do not switch branch, checkout files, stash, reset, clean, stage, commit, merge, rebase, push, pull, or create a worktree. Preserve all existing changes.

### 5.2 Inspect task history

Search tracked and untracked local files for:
- Task 015 specifications, prompts, reports and status records;
- task numbering/ledger conventions;
- progress protocol, execution progress, run lifecycle and event stream references;
- existing task/run state models and persistence.

If an older Task 015 artifact conflicts with this newly approved specification, stop and report before changing implementation or historical records.

### 5.3 Trace one real execution end to end

Read local AGENTS.md and CLAUDE.md completely, then the required project architecture, evidence, mission, roadmap, progress, decision and relevant skill documents. Inspect the relevant source and tests.

Produce a source map containing exact paths, symbols and line ranges for:
1. the public or supported task execution entrypoint;
2. task/run creation and identity assignment;
3. the component that owns lifecycle state;
4. every actual transition and terminal result;
5. stage/progress boundaries, if any;
6. exception, blocked, waiting, cancellation and interruption behavior;
7. serialization/output boundary;
8. persistence boundary and restart/replay behavior;
9. consumer/read API, if any;
10. tests exercising each path.

Do not invent a symbol, file, output contract or transition. For each source-map row, provide a direct source reference. Distinguish current implementation from comments, docs, target architecture and tests.

### 5.4 Classify current capability

Use these classifications separately:
- ABSENT: no implementation exists at the traced runtime boundary.
- PARTIAL: one or more requirements exist but the complete producer-to-consumer contract is not met.
- PRESENT_UNQUALIFIED: implementation appears complete but lacks qualifying evidence.
- PRESENT_QUALIFIED: all relevant contract requirements are already demonstrated.
- UNKNOWN: source or environment does not permit a conclusion.

Do not call UNKNOWN absent. Do not treat documentation as implementation. If the feature is PRESENT_QUALIFIED, do not rewrite it; perform only missing audit/report work and identify the evidence already obtained.

### 5.5 Establish baseline

Use the repository's actual documented test commands. Run:
- directly relevant existing task-runner/progress/event tests;
- related persistence/serialization/consumer tests;
- the full existing regression suite;
- the existing project contract checker, if present.

Record exact commands, environment, exit codes, counts, failures, skips and duration. Do not invent commands from memory. Do not change code to make the baseline green. A pre-existing failure must be recorded as baseline failure and carried forward.

### 5.6 Stage 015-A deliverable

Create a source-trace and gap report in the repository's existing canonical progress/decision location. Do not create a competing progress ledger. Include:
- repository state;
- task-history finding;
- actual execution sequence;
- exact source map;
- current-capability classification;
- existing tests and baseline results;
- missing behavior and concrete failure evidence, if any;
- exact files likely to require changes;
- proposed minimal interface and storage reuse;
- risks, dependencies and scope boundaries.

Stage 015-A passes only when another engineer can identify the real implementation seam and reproduce the recorded baseline without guessing.

---

## 6. Event contract requirements

Stage 015-B must translate these semantic requirements into names/types consistent with existing project conventions. Existing fields may be reused if semantically equivalent. Do not create duplicate fields or identifiers without a demonstrated need.

### 6.1 Required event semantics

Each event must preserve, directly or through an unambiguous existing envelope:
- schema version;
- unique event identity;
- stable logical task identity;
- unique execution/run identity;
- strictly increasing sequence within the run;
- event type;
- post-event task-run state;
- UTC event timestamp;
- actual producer component and version;
- bounded, typed, event-specific payload;
- correlation to an existing case/session/job ID when the architecture has one.

Use a monotonic sequence for ordering. UTC wall time is for chronology, not ordering; clock changes must not reorder events. If elapsed durations are included, use a monotonic clock and document its scope. Do not fabricate monotonic timestamps across process restarts.

### 6.2 Minimum lifecycle semantics

The protocol must distinguish:
- running;
- waiting for a real dependency or user input;
- blocked because a real precondition, permission or policy prevents progress;
- succeeded;
- failed;
- cancelled.

A queued state may be represented only if the actual runtime has a queue boundary. Do not invent queueing to create an event.

A task run may transition through:
- queued → running, if the queue exists;
- queued → blocked, failed or cancelled;
- running → waiting, succeeded, failed, blocked or cancelled;
- waiting → running, failed, blocked or cancelled.

The exact allowed table may be narrowed or extended only when source tracing proves an existing real lifecycle state that must be represented. Every extension requires a documented reason and tests. Terminal states are succeeded, failed, blocked and cancelled for that run. A later retry/resume after a terminal run must use a new run identity and link to the earlier run where the architecture supports it.

A waiting run is non-terminal. A waiting event must not be described as blocked or complete.

Progress/stage events do not themselves change lifecycle state. They may be emitted only while the run is actually running and must identify a stage/operation grounded in runtime boundaries.

### 6.3 No false progress

- Emit events only after the corresponding transition or work boundary actually occurs.
- Do not emit stage_completed before the work returns successfully.
- Do not interpret model-generated prose as proof that a tool or stage executed.
- Do not report percentages unless total work is known and completed work is measured.
- Prefer named stages and real completed/total counters over invented percentages.
- Do not emit progress after a terminal event.
- A stream ending without a valid terminal event is incomplete/unverified, not succeeded.
- A process crash cannot be converted into a fabricated task_failed event unless a later recovery process has evidence to create a clearly attributed recovery/reconciliation event.

### 6.4 Delivery and execution are distinct

Task execution outcome and progress-event delivery/persistence outcome are separate facts. A sink failure must not be silently swallowed. It must be surfaced through an existing reliable error/status channel and must make the progress record incomplete or untrusted.

Do not mislabel a task as failed solely because the reporting sink failed if task execution actually succeeded; equally, do not allow a consumer to claim observed success when its event stream lacks a valid, durable terminal event. Preserve both dimensions.

### 6.5 Ordering, idempotency and integrity

- Sequence must increase strictly within a run.
- Event IDs must be unique.
- Re-delivery of an identical event may be handled idempotently using event identity.
- Conflicting content for the same event ID or sequence must be rejected or surfaced as corruption.
- Sequence gaps, invalid ordering, schema mismatch and conflicting terminal events must be visible to the consumer.
- Never silently sort away or discard contradictory records to manufacture a valid history.

### 6.6 Privacy and bounds

- Allowlist event payload fields.
- Bound event size, string lengths, collection counts and event frequency.
- Exclude credentials, tokens, private keys, raw environment dumps, full prompts/responses, unrelated file contents and unnecessary personal/device identifiers.
- Do not store secrets in event history or diagnostics.
- Redaction must happen before persistence/output, not only in the final report.

---

## 7. Stage 015-B — Contract and tests

1. Translate §6 into a concise schema/state-transition contract using actual source names.
2. Write tests for required fields/types, schema version, identity, sequence, timestamps, producer metadata, allowed transitions, terminal semantics, privacy/size bounds and consumer-visible corruption.
3. Include invalid cases: missing identifiers, invalid type/version, duplicate event ID, duplicate/backwards sequence, sequence gap, illegal transition, multiple terminal events, progress after terminal, malformed payload and secret-like values.
4. Run the tests before implementation and retain actual output.

TDD interpretation: if a new test exposes a missing behavior, show the failing result before the fix. If an existing implementation already passes a correct new test, report BASELINE_ALREADY_PASSES; do not deliberately break code or weaken the test merely to manufacture a red phase. Tests must fail for the intended reason when testing a known missing/invalid behavior.

Stage 015-B passes when the contract and tests are precise, source-aligned and executable. It does not pass if tests merely assert manually constructed example dictionaries while bypassing production validation.

---

## 8. Stage 015-C — Real event production

Integrate event production at the actual lifecycle owner and transition boundaries discovered in 015-A.

Requirements:
- Use the existing runner/orchestrator/state owner. Do not add a parallel runner.
- Event production must be initiated by actual runtime transitions, not by the LLM narrating what it thinks happened.
- Avoid duplicate transition ownership or a second source of truth.
- Keep internal state transitions and emitted event state consistent; validate at the boundary.
- Preserve current task behavior and existing APIs unless a minimal compatibility change is justified.
- Do not add arbitrary event emission calls throughout unrelated modules.
- Do not hard-code a progress script or predetermined event sequence into production code.
- No event may claim a stage was completed before its real completion condition.
- A test-only task may be registered through the real registry/dispatcher to create deterministic safe work, but the real runner, transition logic, serializer, persistence and consumer must not be mocked. Classify this as test-harness integration, not a production workload.
- If no safe deterministic task can exercise the real runner without external services or side effects, report the blocker. Do not fabricate an integration path.

Stage 015-C passes only when a controlled task executed through the actual runner causes the actual producer to emit the expected events, and assertions are based on the observed emitted events.

---

## 9. Stage 015-D — Serialized interface, independent consumer and durability

### 9.1 One supported interface

Expose the event stream using the smallest interface consistent with the current architecture. Inspect first; do not assume CLI, stdout, JSONL, HTTP, MCP or a dashboard.

The interface must provide serialized data that a consumer can validate. Human-readable logs may coexist but cannot be the machine contract. Do not add a second public interface without a documented requirement.

### 9.2 Independent consumer

A consumer must read serialized events through the supported interface or persisted-event read path. It must not inspect the producer's in-memory event list or internal state object.

Given an actual run, the consumer must:
- validate schema and event identities;
- validate sequence and state transitions;
- reconstruct current run state;
- distinguish a terminal result from an incomplete stream;
- expose ordering gaps, corruption, duplicate conflicts and unsupported schema versions;
- preserve execution outcome separately from event-delivery integrity.

The integration test must capture events emitted by the real runner during that same run and feed the serialized representation to the consumer. Do not manually assemble the success stream used to prove producer/consumer integration.

### 9.3 Durability and restart

Reuse the existing canonical transactional event/task store when one exists. No parallel SQLite database or progress file should be created merely because it is convenient.

If Stage 015-A shows no existing store can satisfy a requirement from the mission/evidence contract, document the gap, propose the smallest extension to the canonical store and update the local plan before coding. No new database is authorized by default.

Where persistence is part of the chosen design, demonstrate:
- committed events survive process restart;
- sequence and run identity remain stable;
- partial transaction/write does not create a false terminal state;
- replay does not re-execute the task or mutate the device;
- restart/reconciliation treats a run with no terminal event as incomplete until evidence resolves it.

A transient stream may be used for immediate consumers only if the task's durable-history requirement is independently met through the existing canonical persistence path.

Stage 015-D passes only with an independent consumer and real producer-to-consumer data flow, plus restart/replay evidence where applicable.

---

## 10. Stage 015-E — Failure and recovery integrity

Test failure paths through actual runtime boundaries or controlled fault injection. Do not force destructive failures on the user's machine.

Required scenarios:
1. successful deterministic local task;
2. task-body exception;
3. actual policy/precondition block;
4. actual wait and resume path, if supported;
5. cancellation through the runtime's real cancellation mechanism;
6. process interruption after at least one persisted non-terminal event;
7. event serialization failure;
8. event storage/output sink failure;
9. malformed event and unsupported schema at the consumer;
10. duplicate event ID, conflicting sequence and sequence gap;
11. duplicate or conflicting terminal event;
12. event after terminal state;
13. privacy and maximum-size enforcement.

Use fault injection only at the failure boundary being tested. Do not mock the event producer or bypass the actual lifecycle owner in integration tests. Label unit/fault-injection tests accurately; they are not live environment evidence.

Expected semantics:
- failure remains failed;
- block remains blocked;
- cancellation remains cancelled;
- waiting remains non-terminal until a real resume or terminal outcome;
- interruption with no valid terminal event remains incomplete/unverified;
- event delivery failure remains visible and cannot be silently converted to successful reporting;
- task execution result and telemetry-delivery result remain separately represented;
- no malformed or partial event history can be reconstructed as a clean success.

If the runtime has no wait, resume or cancellation feature, mark that scenario NOT APPLICABLE only with source evidence and an explanation. Do not implement a new unrelated feature solely to satisfy a scenario.

---

## 11. Stage 015-F — Qualification and review

Run and capture:
- all new Task 015 unit tests;
- focused existing task-runner/state/event/persistence/consumer tests;
- the actual runner-to-consumer integration test;
- interruption/restart/replay tests, where applicable;
- the complete existing regression suite;
- the existing project contract/security checker;
- relevant static/type/lint checks already configured by the project.

For every command capture exact command line, environment, exit code, test count, failures, skips and duration. Do not calculate aggregate counts from incomplete output. Separate UNIT, FAULT-INJECTION, TEST-HARNESS INTEGRATION and any real-host evidence.

Review the full diff and identify every changed file. Ensure all pre-existing user modifications remain unchanged and no unrelated file was modified. Do not commit or push.

A fresh independent reviewer/subagent should inspect the task-specific diff where Claude Code supports it. If unavailable, perform a separately documented second-pass review and identify that it was not independent.

---

## 12. Acceptance and stop rules

Task 015 can be marked PASS only if every applicable mandatory criterion in TASK_015_ACCEPTANCE_MATRIX.md is PASS and no unresolved P0/P1 correctness or privacy defect remains in this scope.

Use exactly these result labels per gate and criterion:
- PASS — requirement was executed/inspected and evidence meets the criterion.
- FAIL — observed behavior violates the criterion.
- BLOCKED — required environment, permission, prerequisite or capability was unavailable.
- NOT TESTED — no qualifying test or inspection was performed.
- NOT APPLICABLE — the scenario is unsupported by this runtime; include source evidence and rationale.
- INCONCLUSIVE — available evidence cannot distinguish pass from fail.

No automatic promotion of BLOCKED, NOT TESTED or INCONCLUSIVE to PASS. No aggregate success percentage that hides these states.

Stop and report immediately if:
- local task 015 artifacts conflict materially with this newly authored specification;
- source mapping cannot identify a real lifecycle owner;
- implementation requires changing security/approval policy or unrelated architecture;
- the feature cannot be tested through the actual runner/consumer;
- a safe test would require mutation, credentials, an external network or an unauthorized service;
- preservation of pre-existing changes cannot be guaranteed;
- a baseline regression cannot be distinguished from a new failure.

Do not start Task 016 or Task 022. Task 015 ends with its evidence report and a clear residual-risk statement.

---

## 13. Required final report

Use TASK_015_EVIDENCE_REPORT_TEMPLATE.md. Include:
1. exact branch, HEAD and Git state before/after;
2. historical Task 015 artifact finding;
3. exact source map and file/function references;
4. ABSENT/PARTIAL/PRESENT_UNQUALIFIED/PRESENT_QUALIFIED/UNKNOWN classification;
5. contract and state-transition table;
6. stage-by-stage gate results;
7. changed-file list and reason for each change;
8. exact commands and observed outputs/exit codes;
9. test counts by evidence class, failures, skips and duration;
10. actual producer/serialized data/consumer proof;
11. restart/replay and fault-injection results;
12. privacy review;
13. independent review result and whether it was truly independent;
14. preserved/unresolved risks and non-applicable scenarios;
15. explicit statement that this task does not establish whole-product production readiness.

Never invent an output, test count, source reference, observation, event, test pass or reviewer approval.