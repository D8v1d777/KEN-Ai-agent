# Task 015 — Acceptance and Evidence Matrix

This matrix is authoritative for gate outcomes. It supplements TASK_015_SPEC.md and does not expand scope.

## Result vocabulary

- PASS — requirement was actually inspected or executed and evidence satisfies it.
- FAIL — observed behavior violates the requirement.
- BLOCKED — a real prerequisite, permission, environment or capability was unavailable.
- NOT TESTED — no qualifying inspection or execution occurred.
- NOT APPLICABLE — source evidence proves the path does not exist or is outside the runtime; provide a reason.
- INCONCLUSIVE — evidence cannot distinguish pass from fail.

Never count BLOCKED, NOT TESTED or INCONCLUSIVE as passes. Never aggregate different evidence classes into one undifferentiated test count.

## Stage 015-A — Forensics and baseline

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| A01 | Git preservation | Before-state branch, full HEAD, status, staged/unstaged diff names, untracked files, stash list; same after state | No pre-existing change or Git state is lost or altered |
| A02 | Task history | Search outputs and exact local paths | Prior Task 015 artifacts identified; conflicts preserved and reconciled |
| A03 | Engineering contracts | Read record for local AGENTS.md, CLAUDE.md and required project documents | Relevant contracts read; conflicts explicitly reported |
| A04 | Runtime source map | Exact path/symbol/line ranges from actual local source | Entrypoint-to-consumer path is traceable without guessed names |
| A05 | State ownership | Source references for all lifecycle transitions and terminal results | One real state owner and transition path identified |
| A06 | Serialization and storage | Exact serializer/interface and persistence source references | Actual output and persistence boundaries identified |
| A07 | Existing coverage | Relevant test names, exact commands and full outputs | Existing coverage and holes described accurately |
| A08 | Baseline regression | Commands, environment, exit codes and counts | Baseline recorded; failures/skips retained, not hidden |
| A09 | Capability classification | Evidence supporting selected status | ABSENT/PARTIAL/PRESENT_UNQUALIFIED/PRESENT_QUALIFIED/UNKNOWN justified |

## Stage 015-B — Contract and tests

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| B01 | Versioned event envelope | Schema and types in source | Required metadata present or semantically equivalent fields reused |
| B02 | Stable identities | Tests and runtime values | Task, run and event identities are unambiguous |
| B03 | Ordering | Tests with actual validator/consumer | Sequence strictly increases; duplicate/backwards/conflicting records are surfaced |
| B04 | State transitions | Transition table and tests | Only documented transitions accepted |
| B05 | Terminal integrity | Tests | No events after terminal; no conflicting/multiple terminal results |
| B06 | Progress truthfulness | Tests/source trace | Progress comes from real boundaries; no unsupported percentage or model narrative |
| B07 | Privacy and bounds | Tests | Sensitive content excluded/redacted before persistence/output; size/frequency bounded |
| B08 | TDD evidence | Pre-implementation command output | Missing behavior demonstrated red, or BASELINE_ALREADY_PASSES documented honestly |

## Stage 015-C — Real event production

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| C01 | Actual runner path | Exact command and source trace | Safe task executed through supported real runner/dispatcher |
| C02 | Actual producer | Serialized events captured from that execution | Events created by real state owner, not manually injected |
| C03 | Transition correspondence | Runtime trace and assertions | Every event corresponds to a real post-transition boundary |
| C04 | Identity and order | Captured event set | One run identity, unique event IDs, valid strict sequence |
| C05 | No false completion | Failure/unfinished run evidence | Failed/unrun stages never emitted as completed |
| C06 | Existing behavior preserved | Focused regression output | Existing task semantics and APIs remain intact or minimal changes justified |

## Stage 015-D — Serialized interface, consumer and durability

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| D01 | Supported interface | Source and actual invocation | One existing-compatible machine-readable interface exposed |
| D02 | Independent consumer | Consumer source and command output | Consumer reads serialized data, not producer's in-memory objects |
| D03 | Same-run integration | Captured producer bytes/data plus consumer result | Actual output from one real runner execution is consumed |
| D04 | Corruption visibility | Consumer tests | Invalid schema/version, identity conflict, sequence gap and bad transitions are surfaced |
| D05 | Incomplete stream | Run without terminal event | Consumer reports incomplete/unverified, never succeeded |
| D06 | Canonical persistence | Storage source and restart/replay output | Existing durable store reused; no competing store |
| D07 | Restart/replay | Process-restart and replay commands/output, if persistence applies | Events survive restart; replay is read-only and does not re-run task |
| D08 | Partial-write behavior | Fault-injection output | Partial writes cannot create a false terminal result |

## Stage 015-E — Failure and recovery

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| E01 | Task exception | Actual runner/fault test output | Failed task remains failed |
| E02 | Policy/precondition block | Actual policy path test | Blocked remains blocked and is not success |
| E03 | Waiting/resume | Actual path test, or source evidence for N/A | Waiting is non-terminal; resume is a real transition |
| E04 | Cancellation | Actual cancellation path test, or source evidence for N/A | Cancellation is visible and not success |
| E05 | Process interruption | Subprocess interruption and restart output, if durability applies | Missing terminal event remains incomplete/unverified |
| E06 | Serialization failure | Fault-injection result | Failure surfaced; no invented valid event |
| E07 | Sink/storage failure | Fault-injection result | Reporting integrity fails visibly; task outcome remains separate |
| E08 | Duplicate/conflicting events | Consumer test output | Conflicts are surfaced, not silently normalized |
| E09 | Privacy and payload limits | Security-focused test output | Secrets and unbounded payloads cannot leak through event path |
| E10 | Unsupported paths | Exact source references | NOT APPLICABLE only where runtime demonstrably lacks the behavior |

## Stage 015-F — Qualification

| ID | Requirement | Evidence required | PASS condition |
|---|---|---|---|
| F01 | Task 015 tests | Exact command/output/exit code | All applicable tests pass |
| F02 | Focused regression | Exact commands/output | Relevant existing suites pass or baseline failures are explicitly separated |
| F03 | Full regression | Complete output and reconciled counts | No new regression; all counts reliable |
| F04 | Contract/security checker | Command and output | Existing checker passes |
| F05 | Diff review | Full changed-file list and review notes | Only task-authorized changes; no unrelated modifications |
| F06 | State preservation | Before/after Git evidence | Existing branch/HEAD/modifications/stash preserved |
| F07 | Independent review | Reviewer identity/process and findings | Fresh reviewer completed, or non-independent second-pass limitation disclosed |
| F08 | Final report integrity | Completed evidence report | Each claim has evidence; no fabricated results or inflated claims |

## Evidence classes

- SOURCE INSPECTION — implementation/docs read; not execution evidence.
- UNIT — isolated code behavior.
- FAULT INJECTION — controlled failure injected at one boundary.
- TEST-HARNESS INTEGRATION — real runner/producer/serializer/consumer exercised using a deterministic test task; not proof of a production workload.
- REAL RUNTIME RUN — supported KEN entrypoint executes a real task in the recorded environment.
- RESTART/REPLAY — persisted event history reloaded after process restart without re-executing the task.

A task PASS requires all mandatory applicable criteria. Task 015 PASS does not establish whole-product production readiness.