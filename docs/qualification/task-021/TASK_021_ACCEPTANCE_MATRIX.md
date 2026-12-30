# Task 021 — Acceptance and Evidence Matrix

This matrix supplements TASK_021_SPEC.md. It is not permission to widen the task.

| ID | Requirement | Evidence required | PASS condition | Non-pass classification |
|---|---|---|---|---|
| A01 | Working-tree preservation | Before/after branch, HEAD, status, stash output | No branch/HEAD/stash mutation; pre-existing changes retained | FAIL if changed; BLOCKED if baseline cannot be established |
| A02 | Local Windows host | Actual OS/build, architecture and non-elevated privilege evidence | Test runs on the real Windows host as ordinary user | BLOCKED if not Windows or not actual host |
| A03 | Existing capability | Source path, function/dispatch path, capability ID and schema | Capability exists in current implementation and is read-only | BLOCKED if absent/unclear |
| A04 | No privileged/network dependency | Source inspection plus observed execution context | No elevation, external network, service, or new dependency needed | BLOCKED if required |
| A05 | Real invocation | Exact command and invocation path; exit code | Actual adapter public path executed | FAIL if test substitutes mock/fixture; BLOCKED if unavailable |
| A06 | Typed observation | Redacted representation of actual returned fields | Conforms to existing schema and validity semantics | FAIL if malformed or fields are fabricated |
| A07 | Provenance | Actual origin enum/field and is_live_telemetry result | Direct observation correctly recognized | FAIL if simulated/user/cached data treated live |
| A08 | No success laundering | Actual status and interpretation assertions | Invocation success does not automatically imply healthy state | FAIL if success is treated as health |
| A09 | Negative paths | Existing tests for timeout, denial, empty, malformed, unsupported | All relevant failure tests remain non-success | FAIL if any failure converts to success |
| A10 | Regression | Per-module full output and exit code | All established applicable tests pass; totals reconciled | FAIL on real failure; UNRECONCILED if counts cannot be computed |
| A11 | Release contract | Exact command, output and exit code | Checker passes | FAIL otherwise |
| A12 | Diff discipline | Final status and changed-file list | Only authorized task files changed | FAIL on unrelated modification |
| A13 | Evidence privacy | Redacted evidence/report review | No secrets or unnecessary personal/system identifiers retained | FAIL if sensitive data exposed |
| A14 | Honest reporting | Completed evidence report | Every claim mapped to source/execution or marked NOT TESTED/BLOCKED | FAIL if claims are invented or overstated |

## Evidence classes

- LIVE WINDOWS INTEGRATION: Actual adapter invocation on the real Windows host, no mocked adapter boundary, fixtures, simulations, monkeypatches, or canned output.
- UNIT: Isolated implementation test; useful but not live evidence.
- MOCKED INTEGRATION: A component interacts with a mocked external boundary; not live evidence.
- FIXTURE / SIMULATED: Predefined data; code-path evidence only.
- SOURCE INSPECTION: The implementation and contracts were read; not execution evidence.
- NOT TESTED: No qualifying execution occurred.
- BLOCKED: A required environment, permission, prerequisite, or capability was unavailable.

## Result rules

1. Never aggregate evidence classes into one undifferentiated test count.
2. Never count skipped or blocked tests as passed.
3. Never infer a pass from absence of an error message; require exit code and expected assertions.
4. Never infer actual integration from a test file name.
5. Never use a mock/fixture to satisfy A05 or A06.
6. A PASS for Task 021 qualifies only the one selected Windows capability and tested host conditions.
7. Task 021 PASS does not imply KEN production readiness.