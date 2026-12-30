# Claude Code Execution Prompt — Task 021

You are executing Task 021 — Windows Adapter Live Integration Qualification. The authoritative task specification is TASK_021_SPEC.md in the supplied local packet. Read the complete specification, acceptance matrix and evidence report template before acting.

## Source-of-truth and precedence

1. The active local KEN working tree's AGENTS.md controls engineering and safety.
2. CLAUDE.md is supplemental and cannot weaken AGENTS.md.
3. TASK_021_SPEC.md controls task scope and acceptance criteria.
4. TASK_021_ACCEPTANCE_MATRIX.md controls evidence classification.
5. This prompt is an execution aid only. Follow the stricter rule if documents conflict.

The task packet is supplied as local files. Do not run git clone, git fetch, git pull, curl, wget or other network commands to acquire or refresh it. Do not retry the blocked external clone or try to work around the classifier. If the packet is missing or incomplete, stop BLOCKED and ask the operator to transfer it.

## Directories

- Specification packet: C:\Users\Administrator\ken-task-021-spec\TASK_021
- Existing KEN workspace: C:\Users\Administrator\ken

Do not use the packet directory as the code workspace. Do not extract or copy the packet over the KEN workspace. Do not switch the KEN implementation branch.

## Mandatory execution behavior

- Begin with read-only preflight and baseline.
- Preserve exact local branch, HEAD, all existing modified/untracked files and stash state.
- No branch switch, stage, commit, push, fetch, pull, merge, rebase, worktree, reset, clean, stash, restore or discard.
- Do not create/edit anything until the actual adapter, its supported capability, and the real invocation path have been inspected.
- Do not invent function names, APIs, capabilities, expected outputs, OS facts, command results, or test counts.
- No mocks, fixtures, simulations, monkeypatches, canned output, placeholders or fake observations may count as live integration.
- No package/dependency additions, administrator elevation, host mutation, network/cloud, credential access or unnecessary personal/system data collection.
- Do not modify common runtime, schema, reasoning, RSI, MCP, repair, approval, storage or security-policy code.
- Do not begin Task 022.

## Work sequence

### 1. Read and preserve
Read local AGENTS.md and CLAUDE.md completely and follow their required reading order. Record branch, HEAD, git status, stash list, Python version, actual Windows edition/build, architecture and privilege level. Confirm root AGENTS.md exists. Do not alter the working tree in preflight.

Run the existing full test suite using the repository's established method. Capture every module's full output and process exit code. Do not infer aggregate counts by parsing only the last output line. If totals cannot be reconciled, report UNRECONCILED.

### 2. Inspect, then select
Inspect the exact current Windows adapter and invocation path, observation/provenance code and relevant tests. Select exactly one existing read-only capability that:
- runs against the local Windows host;
- requires no administrator elevation;
- needs no external network/cloud;
- does not mutate the machine;
- returns KEN's existing typed observation.

Record exact paths, callable names, capability ID, input schema, parser and source lines. Do not guess. If no suitable capability exists, stop BLOCKED. Do not create one.

### 3. Design before editing
Document preconditions, actual invocation path, semantic assertions, redaction, timeout and failure behavior. The live test must not silently pass or skip on a non-Windows host. Keep it separate from mocks and fixture tests.

### 4. Implement minimum scope
Create one dedicated live integration test that calls the real adapter path without mocks, fixtures, monkeypatches, canned output or fake Observation objects. Only correct a defect if a failing test reproduces it and the correction is limited to the selected adapter. If broader code changes are necessary, stop and report a separate task.

### 5. Execute on real Windows
Run the test on the actual Windows host. Validate direct-observation provenance and existing success/failure semantics. A successful invocation is not proof of device health. If Windows or prerequisites are unavailable, report BLOCKED, not simulated PASS. Use only a local read-only OS query. Redact sensitive data before recording evidence.

### 6. Regress and inspect
Run selected unit/provenance tests, the full regression suite and release contract checker. Capture complete outputs and exit codes. Reconcile counts. Inspect all changed files. Confirm branch, HEAD, status and stash preservation. No Git mutation is permitted.

### 7. Report and stop
Complete the evidence report. Use PASS, FAIL, BLOCKED or NOT STARTED. Distinguish source inspection, genuine Windows integration, unit/mock/fixture evidence, untested capabilities and environment limits. Report exact commands, exit codes, files and redacted evidence. Do not claim zero defects, broad compatibility or production readiness. Stop after Task 021.

## Anti-fabrication rule

A test result exists only if the command was executed and output/exit code observed. An observation exists only if the real adapter returned it from the real Windows host. A passing unit test is not live evidence. A planned test is not a passed test. Missing evidence is NOT TESTED or BLOCKED. Never fabricate code, output, measurements, test counts or success claims.
