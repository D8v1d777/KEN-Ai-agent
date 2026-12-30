# Task 021 — Windows Adapter Live Integration Qualification Report

Complete this report only with observed evidence. Do not leave TBD, TODO, PASS?, invented sample outputs, or unverified claims. Use NOT TESTED or BLOCKED where evidence is absent.

## 1. Overall result

Choose exactly one: PASS / FAIL / BLOCKED / NOT STARTED.
State the exact reason. Do not declare production readiness.

## 2. Source baseline and preservation

- Repository path:
- Branch before / after:
- HEAD before / after:
- Working-tree status before / after:
- Existing modified files preserved:
- Existing untracked files preserved:
- Stash state before / after:
- AGENTS.md present and read:
- CLAUDE.md and required docs read:

## 3. Actual host and environment

- Windows edition/version/build:
- Architecture:
- Python version:
- Execution identity / non-elevated confirmation (no username):
- Network disconnected or not required:
- Other relevant prerequisites:

Do not include hostname, username, serial, IP/MAC, SSID, tokens, environment variables, or raw private paths unless strictly necessary. Redact before saving.

## 4. Selected capability and source trace

- Adapter source path:
- Public entrypoint / dispatch path:
- Capability identifier (exact from source):
- Input schema (exact from source):
- Parser and normalized output schema:
- Permission requirements:
- Timeout and output bounds:
- Source lines / identifiers inspected:
- Reason this capability is read-only and safe:
- Reason it requires no external network or admin:

## 5. Test classification

| Test / command | Evidence class | Actual host? | Exit code | Result | Evidence reference |
|---|---|---|---:|---|---|

Do not place unit, mocked, fixture, simulated, and live results in the same category.

## 6. Live Windows execution evidence

- Exact command:
- Start/end time with timezone:
- Exit code:
- Actual adapter path invoked:
- Actual result schema validation:
- Actual provenance/origin:
- is_live_telemetry result:
- Redacted normalized observation summary:
- Content hash, if used:
- Confirmation no raw sensitive output was retained:

If the command did not actually execute on Windows, state NOT TESTED or BLOCKED; do not fill this section with a simulation.

## 7. Negative/failure-path validation

For each relevant path, cite the exact unit/fault-injection test and result. Do not manufacture live failures on the host.

| Case | Test source | Actual result | Classification |
|---|---|---|---|
| Permission denied | | | |
| Timeout | | | |
| Missing executable / capability | | | |
| Empty output | | | |
| Malformed output | | | |
| Unsupported platform | | | |

## 8. Regression and release verification

- Per-module test commands and exit codes:
- Module count:
- Passed:
- Failed:
- Skipped:
- Blocked:
- Unreconciled modules/counts:
- Release contract checker command/output/exit code:

Do not derive totals from the last output line alone. Preserve complete per-module output or a verifiable artifact reference.

## 9. Files changed

List every created, modified, and untracked task artifact. Explain why it is within scope. State explicitly if runtime code was unchanged.

## 10. Findings and unresolved issues

For each finding, provide source evidence, reproduction result, impact, and classification. Separate confirmed defects from missing evidence and optional improvements.

## 11. Acceptance matrix

| ID | PASS / FAIL / BLOCKED / NOT TESTED | Evidence |
|---|---|---|
| A01–A14 | | |

## 12. Final conclusion

State exactly what this single capability test demonstrates and what remains untested. Do not claim whole-product production readiness, broad platform compatibility, diagnostic accuracy, or repair safety from this task.

## 13. Git and user-state integrity

Confirm branch, HEAD, stash, and all pre-existing changes were preserved. Confirm no staging, commit, push, pull, merge, cherry-pick, rebase, worktree, reset, clean, stash, restore, or branch switch occurred. Record the single explicitly authorized `git fetch --no-tags origin main` used only to obtain task documents; verify only FETCH_HEAD changed and branch, HEAD, index, working tree and stash were preserved.