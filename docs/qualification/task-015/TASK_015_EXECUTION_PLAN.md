# Task 015 — Progressive Implementation Plan

> **Execution rule:** Work gate by gate. Do not begin a dependent gate until the current gate's acceptance evidence exists. The source-specific file map is created during 015-A; implementation paths must not be guessed in advance.

**Goal:** Expose real KEN task lifecycle transitions as a versioned machine-readable event stream consumed independently and reconstructed without false success.

**Architecture:** Reuse the existing task runner and lifecycle owner. Reuse the canonical event/persistence mechanism where possible. Add only the smallest structured producer, serialization boundary and independent consumer necessary to close demonstrated gaps.

**Tech Stack:** Existing project language, runtime, schemas, storage and test framework. No new dependency is authorized by default.

**Spec:** TASK_015_SPEC.md

## Global constraints

- Local implementation only on the existing verified feature branch.
- Preserve all existing modifications, untracked files, stash state, branch and HEAD.
- No stage/commit/push/merge/rebase/checkout/reset/clean/stash or branch switch.
- No new database, framework, dashboard, server or unrelated subsystem without a proven requirement and approved scope reconciliation.
- No model-generated claim may be used as proof that a runtime transition occurred.
- No test may mock the producer, serializer, persistence and consumer as a group and then call that end-to-end.
- All evidence labels must distinguish unit, fault-injection, test-harness integration and real runtime evidence.
- Follow AGENTS.md and CLAUDE.md; never weaken safety or existing acceptance gates.

## Review focus

1. A task throws after emitting progress: the consumer must not infer success.
2. An event sink fails while the underlying task executes: task result and reporting integrity must remain distinct.
3. A process exits without terminal event: the reconstructed run must be incomplete/unverified.
4. A duplicate sequence or event ID has conflicting content: consumer must surface corruption.
5. A model claims a stage completed but the actual operation failed or never ran: no completion event may be emitted on that claim.

Exact source files are intentionally unresolved until 015-A. That is a safety requirement, not a missing planning step.

---

## Task 015-A: Local runtime forensics and baseline

**Mutation boundary:** Read-only inspection and test execution. No source changes.

- [ ] Read the local engineering contracts and required architecture/evidence/mission/roadmap/decision/progress documents.
- [ ] Capture exact branch, HEAD, status, staged/unstaged modifications, untracked files, stash list and remotes.
- [ ] Search local tracked and untracked files for historical Task 015 material and progress/event protocol artifacts.
- [ ] Stop and report if an older Task 015 specification conflicts with this approved packet.
- [ ] Trace one actual task run from supported entrypoint through lifecycle owner, transitions, terminal outcome, output serialization, persistence and consumer.
- [ ] Build a source map with exact paths, symbols and line ranges.
- [ ] Run focused and full baseline tests using actual repository commands; record all output/exit codes.
- [ ] Classify current implementation as ABSENT, PARTIAL, PRESENT_UNQUALIFIED, PRESENT_QUALIFIED or UNKNOWN.
- [ ] Identify exact candidate files and a minimal design that reuses existing interfaces.
- [ ] Write the source-trace/gap report to the existing canonical progress or decision document; do not create a competing ledger.

**Gate A output:** Source map, gap classification, baseline evidence, exact change-scope map and explicit approval-to-proceed status. No code changes.

## Task 015-B: Contract and tests

**Files:** Exact schema/validator/test locations are selected from the 015-A source map.

- [ ] Define semantic envelope, lifecycle event types, state transitions, terminal rules, sequence/idempotency semantics, privacy bounds and consumer integrity behavior.
- [ ] Reuse existing event models and IDs where semantically equivalent.
- [ ] Add tests for valid and invalid schemas, state transitions, identity, ordering, duplicate/conflicting events, terminal semantics and payload bounds.
- [ ] Execute tests before implementation. Capture actual red output for demonstrated gaps.
- [ ] Where implementation already satisfies a test, record BASELINE_ALREADY_PASSES. Do not break it to fabricate a RED result.
- [ ] Review test quality to ensure tests exercise production validators/state owners rather than only local example dictionaries.

**Gate B output:** Contract, state-transition table, tests and actual pre-implementation results.

## Task 015-C: Runtime event production

**Files:** Only the lifecycle owner and minimum supporting module identified in 015-A.

- [ ] Add event creation at real runtime transitions; no LLM narration-based events.
- [ ] Ensure event state reflects the actual post-transition state.
- [ ] Keep event production behind the existing state owner; no competing state machine.
- [ ] Preserve existing task behavior and external APIs except for a justified minimal interface.
- [ ] Use bounded, privacy-minimized payloads and source-derived progress fields.
- [ ] Run focused tests after each coherent change; inspect complete failure output.
- [ ] Execute one safe deterministic task through the real runner and capture events created by the real producer.

**Gate C output:** Real-runner evidence of actual event production with source references and tests.

## Task 015-D: Serialized interface, consumer and durability

**Files:** Use existing serialization, read and persistence boundaries wherever possible.

- [ ] Expose one machine-readable interface consistent with the discovered runtime.
- [ ] Ensure human-readable logging is not mistaken for the machine contract.
- [ ] Implement or complete an independent consumer that receives serialized data, not producer in-memory objects.
- [ ] Validate schema, identity, order, transitions, duplicate/conflicting events, sequence gaps and missing terminal state.
- [ ] Exercise the actual producer and consumer in the same controlled run; feed the observed serialization to the consumer.
- [ ] Reuse canonical transactional storage. Do not create a parallel store.
- [ ] Where persistence is part of the design, test restart, replay and partial-write behavior without re-executing the task.

**Gate D output:** Actual producer-to-serialized-interface-to-consumer evidence and durability evidence where applicable.

## Task 015-E: Failure and recovery integrity

- [ ] Exercise actual task exception, policy block, cancellation and wait/resume behavior where supported.
- [ ] Exercise process interruption after a non-terminal event and verify incomplete state after restart.
- [ ] Fault-inject serialization and sink failure at the relevant boundary; do not mock the producer.
- [ ] Validate malformed schema, unsupported version, duplicate/conflicting identity/sequence, sequence gap, conflicting terminal and post-terminal event.
- [ ] Check secret/PII leakage and event-size/frequency bounds.
- [ ] Confirm task execution outcome and telemetry-delivery outcome remain separate.
- [ ] Mark unsupported paths NOT APPLICABLE only with source evidence and a reason.

**Gate E output:** Failure matrix with exact test commands, outputs and truthful PASS/FAIL/BLOCKED/NOT TESTED/NOT APPLICABLE classification.

## Task 015-F: Qualification and review

- [ ] Run all Task 015 tests.
- [ ] Run relevant existing task-runner, state, event, serialization, persistence and consumer suites.
- [ ] Run the actual runner-to-consumer integration.
- [ ] Run the complete regression and the established contract/security checker.
- [ ] Capture commands, environment, exit codes, counts, failures, skips and durations.
- [ ] Inspect the complete diff and changed-file list.
- [ ] Verify all pre-existing Git changes and stash state remain preserved.
- [ ] Obtain a fresh independent review if available; otherwise perform a documented second-pass review and state that it was not independent.
- [ ] Complete the evidence report and list all residual risks.

**Gate F output:** Task 015 qualification report. Stop; do not start another task.

---

## Gate progression rule

A gate may be PASS, FAIL, BLOCKED, NOT TESTED, NOT APPLICABLE or INCONCLUSIVE. Dependent gates do not start after FAIL/BLOCKED/INCONCLUSIVE until the issue is resolved or the task is stopped. A gate cannot be promoted by narrative assurance.

The implementer must keep the repository's canonical progress record current. Do not create a competing task ledger unless 015-A proves none exists and the reason is documented.