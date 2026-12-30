# Claude Code Execution Prompt — Task 021

You are executing Task 021 — Windows Adapter Live Integration Qualification. The authoritative task specification is TASK_021_SPEC.md in this same directory. Read the complete specification, TASK_021_ACCEPTANCE_MATRIX.md, and TASK_021_EVIDENCE_REPORT_TEMPLATE.md before acting.

## Source-of-truth and precedence

1. The active local KEN working tree's AGENTS.md is the controlling engineering/safety contract.
2. The active local CLAUDE.md is supplemental and cannot weaken AGENTS.md.
3. TASK_021_SPEC.md defines task scope and acceptance criteria.
4. TASK_021_ACCEPTANCE_MATRIX.md defines evidence classifications.
5. This prompt is an execution aid only. If documents conflict, follow the stricter rule and report the conflict.

Do not use the documentation repository clone as the KEN codebase. The task packet branch contains specifications; the user's implementation branch and working tree are separate.

## Offline acquisition procedure

Git cannot clone or fetch while fully offline. If network is available before execution, acquire the task packet into a separate staging directory, never over the KEN working tree:

    git clone --single-branch --branch docs/task-021-windows-adapter-qualification https://github.com/D8v1d777/KEN-Ai-agent.git C:\Users\Administrator\ken-task-021-spec

Then use only:

    C:\Users\Administrator\ken-task-021-spec\docs\qualification\task-021\

as the task specification source. If the system is already offline, use the pre-transferred task packet and verify TASK_021_SHA256SUMS.txt. Do not attempt network access, web research, package downloads, or remote Git operations during the offline run.

## Mandatory execution behavior

- Begin with read-only preflight and baseline.
- Work only in the existing KEN workspace and only within Task 021 scope.
- Preserve exact local branch, HEAD, all modified/untracked files and stash state.
- Do not branch-switch, stage, commit, push, fetch, pull, merge, rebase, create worktrees, reset, clean, stash, restore, or discard files.
- Do not create or edit anything until the actual adapter, its supported capability, and test path have been inspected.
- Do not invent function names, capabilities, expected outputs, OS facts, command results, or test counts.
- Do not substitute mocks, fixtures, simulations, monkeypatches, canned output, or placeholder code for live integration.
- Do not add packages or dependencies.
- Do not run as administrator.
- Do not mutate the Windows host.
- Do not access credentials, private user data, or unnecessary system identifiers.
- Do not modify common runtime, schema, reasoning, RSI, MCP, repair, approval, storage, or security policy code.
- Do not begin Task 022.

## Work sequence

### 1. Read and preserve

Read local AGENTS.md and CLAUDE.md completely and follow their required reading order. Capture branch, HEAD, git status --short, full status, stash list, Python version, Windows edition/build, architecture and current privilege level. Confirm Task 020's root AGENTS.md exists. Do not alter the working tree in this phase.

Run the existing full suite using the repository's established method. Capture each module's full output and process exit code. Do not rely on the final output line alone to derive totals. A module whose output cannot be understood is UNRECONCILED, not implicitly passing.

### 2. Inspect, then select

Read the exact current Windows adapter source and code path that invokes it. Read observation/provenance code and related tests. Select exactly one already-implemented read-only Windows capability that:

- can run against the local Windows host;
- requires no administrator elevation;
- needs no external network or cloud service;
- does not mutate the machine;
- produces an observation under KEN's current typed contract.

Record file paths, callable names, capability identifier, argument schema, output parser and source-line references. Do not guess. If no such capability exists, stop as BLOCKED and report the exact reason. Do not add a new capability.

### 3. Design the live test before editing

Write down the test's preconditions, actual invocation path, semantic assertions, redaction requirements, timeout and failure behavior. Ensure the live test cannot be counted as passed on a non-Windows host. Keep it separate from fixture/unit test aggregation. Define expected evidence before running it.

### 4. Implement the minimum

Create a dedicated live integration test that calls the real adapter path with no mocking, fixtures, monkeypatches, canned outputs or fake Observation objects. Do not alter production code unless a concrete failing test proves an adapter-local defect. Any code fix must be the smallest change in the selected adapter, grounded in the current contract and supported by a failing test first.

If a fix would require changes outside the adapter and its dedicated test, stop and propose a separate task. Do not broaden scope.

### 5. Execute on actual Windows

Run the dedicated integration test on this actual Windows machine. Verify direct-observation provenance and existing success/failure contracts. Do not equate command success with system health. If the host is not Windows, the probe is unavailable, or prerequisites are missing, report BLOCKED with evidence; do not run a simulation as a substitute.

Use only a local read-only OS query. Keep raw output in memory. Redact personal/system identifiers before recording evidence.

### 6. Regress and inspect

Run selected unit tests, observation/provenance tests, complete regression suite and release contract checker. Capture full outputs and exit codes. Reconcile all counts. Inspect every changed file. Confirm branch, HEAD, status and stash state are preserved except for the specifically authorized new test or adapter-local correction. No Git mutations are permitted.

### 7. Report and stop

Complete the evidence report. Use PASS, FAIL, BLOCKED, or NOT STARTED exactly as defined. Clearly separate:

- source-inspection evidence;
- actual Windows live-integration evidence;
- unit/mock/fixture evidence;
- untested capabilities;
- environment limitations.

Report exact files touched, exact commands, exit codes, actual results and redacted evidence. Do not leave TODO/TBD/placeholders. Do not claim zero defects, universal compatibility, or production readiness. Stop after Task 021; do not start another task.

## Anti-fabrication rule

A test result exists only if the command was actually executed and its output/exit code observed. An observation exists only if the real adapter returned it from the real Windows host. An integration test exists only if it executes the real adapter path without replacement of the relevant boundary. A passing unit test is not live evidence. A planned test is not a passed test. Missing evidence is NOT TESTED or BLOCKED.

If you cannot establish a fact from inspected source or actual execution, say so plainly. Never make up code, output, values, test counts, source references, or successful results to satisfy this task.