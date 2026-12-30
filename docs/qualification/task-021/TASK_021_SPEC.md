# TASK 021 — Windows Adapter Live Integration Qualification

**Task type:** Narrow, evidence-led qualification and defect correction  
**Status:** Newly authored specification  
**Predecessors:** Task 019 qualification baseline; Task 020 repository contract restoration  
**Target implementation branch:** feat/ken-agentic-next-generation (existing local branch only)  
**Target host:** The actual Windows machine on which KEN is being developed. Earlier reports identify an HP ProBook 430 G3 with Windows 11 Pro and 8 GB RAM; re-detect the host and do not assume those details remain accurate.  
**Primary target:** One real, read-only capability already implemented by windows_adapter.

---

## 1. Purpose

Task 019 identified the main remaining qualification gap: no actual integration tests or real-device validation tests. Task 020 resolved the repository contract and test-count discrepancies, but did not address live integration.

Task 021 must demonstrate that one existing Windows adapter capability executes on the real Windows host, obtains real operating-system data, converts it into KEN's existing typed observation contract, and preserves direct-observation provenance and failure semantics.

This task does not qualify KEN as a whole, prove diagnostic accuracy, validate every adapter, or authorize production release.

## 2. Scope

### In scope

1. Inspect the actual Windows adapter source (for example adapters/windows_adapter.py, or the real path discovered in the working tree), its registration/dispatch path, observation schema, and relevant unit tests.
2. Identify one existing, genuinely read-only capability supported by the current implementation and executable on the actual Windows host.
3. Confirm the exact adapter entrypoint, inputs, permissions, dependencies, output parser, observation fields, provenance, and failure behavior from source code. Do not infer names or APIs from this specification.
4. Add a dedicated live integration test under repository conventions, without replacing or weakening unit tests.
5. Run that test on the actual Windows host, with no mocks, fixtures, monkeypatches, canned outputs, synthetic observations, or external service dependency.
6. Correct a directly reproduced, narrowly scoped defect in the selected Windows adapter only when the failing test proves it and the correction is permitted by AGENTS.md.
7. Re-run selected adapter unit tests and the full established regression suite after any code change.
8. Produce a redacted, reproducible evidence report.

### Out of scope

- Adding new diagnostic capabilities or widening the Windows support matrix.
- Testing Linux, Android, Docker, Kubernetes, MCP servers, network scanning, or unrelated adapters.
- Testing repair execution or performing any system mutation.
- Changing the observation schema, core orchestrator, reasoning engine, RSI engine, trust registry, approval model, case-store schema, or security policy.
- Adding dependencies, services, background daemons, Docker, WSL2, VMs, AppContainer, or cloud services.
- Making product-wide accuracy, reliability, offline-capability, or production-readiness claims.
- Fixing unrelated defects discovered during inspection. Record them separately.

If the selected adapter requires a change outside this scope, stop and report the blocker rather than broadening the task.

## 3. Mandatory source inspection before coding

Read the local repository's complete AGENTS.md and CLAUDE.md, then the required architecture/evidence/roadmap documents. Inspect the real implementation and tests. Trace:

- Windows adapter public entrypoint and supported capability identifiers.
- Adapter registration and the runtime call path used to invoke it.
- Any subprocess/native API boundary, executable path, argument construction, timeout and output limit.
- Parser behavior for valid, empty, malformed, denied and unsupported output.
- Construction of the typed Observation and required metadata.
- Exact ObservationOrigin or equivalent enum value used for real direct observations.
- is_live_telemetry() and observation_success() rules.
- Existing tests proving mocks/fixtures are isolated from live telemetry.

Do not assume identifiers such as probe, system_info, process_list, or a function signature. Use only names and schemas found in the current source.

Before implementation, document the selected capability, why it is safe, why it is available on the host, and which source lines prove its API and output contract. If no existing read-only Windows capability can execute on the actual host without administrative elevation or external network access, mark the task BLOCKED. Do not implement a new capability to make the task appear successful.

## 4. Safety and operating constraints

- Run on the actual Windows host, not a Linux compatibility layer, mock environment, VM, or fixture runner presented as Windows.
- Use the least-privileged ordinary user account. Do not request administrator elevation.
- Select only a read-only local OS query. No writes, service changes, process termination, registry edits, firewall changes, package installation, network scanning, credential access, or repair actions.
- No Internet or cloud access may be required for the selected probe. The test must be runnable after the task packet is downloaded and the machine is offline.
- Do not print, persist, or upload raw usernames, process command lines, environment variables, tokens, serial numbers, network identifiers, personal paths, or unrelated host information.
- Redact sensitive fields before they enter logs or persistent evidence. Prefer a compact normalized result, metadata, and content hash over raw output.
- Never claim that a successful adapter invocation proves the device is healthy. Invocation status, observation status, interpretation, and repair outcome remain separate.
- Permission denial, missing executable, timeout, unsupported platform, empty output, parse error, or malformed output must remain typed non-success states.
- Do not weaken existing guards or convert unavailable/failed outcomes into successful observations to make the live test pass.

## 5. Test design requirements

The live test must exercise the real public adapter path. It must not call a parser-only helper and describe that as live integration. It must not patch the adapter, replace OS calls, mock subprocesses, inject fixture output, or monkeypatch observation origin.

Using the actual returned object and source-defined enums/fields, verify:

1. The adapter is running on Windows and the probe targets the local host.
2. The actual adapter invocation occurred.
3. The result conforms to the existing typed observation schema.
4. The observation identifies real/direct observation origin, not simulated, fixture, replayed, cached, or user-reported.
5. Required target, capability, timestamp/order, adapter/parser version, validity, and provenance fields are present as required by the existing contract.
6. The normalized measurement is non-placeholder and structurally valid under the real parser's contract.
7. Successful invocation is not automatically interpreted as a healthy device state.
8. The live observation is accepted by is_live_telemetry() only when its actual provenance justifies it.
9. A fixture or simulated observation remains excluded from live telemetry in existing unit/contract tests; do not change this invariant.
10. Failures, empty output, malformed output, permission denial, timeout, and unsupported-platform behavior remain non-success. Exercise these through existing unit/fault-injection tests; do not force real host failures or modify the machine to manufacture them.

Use semantic assertions, not hard-coded machine-specific values. Validate types and contractually required structure. Do not assert the operator's exact Windows build, hostname, username, or process list.

If output naturally contains sensitive information, do not persist it. Tests should validate in memory and emit only a redacted summary.

## 6. Execution phases

### Phase A — Preserve and baseline

- Record current branch, exact HEAD, tracked modifications, staged changes, untracked files, and stash list.
- Confirm the branch is still feat/ken-agentic-next-generation.
- Confirm Task 020's AGENTS.md exists in the local working tree.
- Preserve all existing user changes and the existing stash.
- Do not switch branches, stage, commit, push, pull, merge, rebase, create worktrees, reset, clean, stash, or restore files.
- The operator explicitly authorizes exactly one remote read to acquire this task packet from the repository's `main`: `git fetch --no-tags origin main`. Verify `origin` points to `D8v1d777/KEN-Ai-agent` without printing credentials. This fetch may update only `FETCH_HEAD`; it must not alter the active branch, HEAD, index, working tree, stash, or other refs.
- Do not clone the repository. Do not fetch any other branch/ref. Do not merge, cherry-pick, pull, or switch to `main`.
- Extract only `docs/qualification/task-021/` from `FETCH_HEAD` into a separate task-spec staging directory using `git archive`. Verify the included SHA-256 manifest before reading/executing the task.
- If the single authorized fetch is blocked or fails, stop with `BLOCKED`. Do not retry through curl, wget, browser automation, scripts, alternate remotes, smaller network requests, or another workaround. Request a local packet transfer instead.
- Record Python version, actual Windows edition/build, architecture, and privilege level without collecting secrets.
- Run the full existing 43-module regression using the repository's established per-module command convention. Capture each module's complete output and exit code. Do not count tests by parsing only the last output line. If totals cannot be reliably parsed, report module-level results and mark aggregate test count NOT RECONCILED.

### Phase B — Select one real capability

- Inspect the current Windows adapter implementation and choose one existing, read-only, local capability.
- Document its exact source path, callable/dispatch path, required inputs, expected normalized output, permissions and timeout.
- Prove from code that it is not a simulation or fixture.
- Confirm it needs no admin elevation, external network, paid service or added dependency.
- If any condition cannot be established, stop with BLOCKED and explain why.

### Phase C — Implement the live integration test

- Add only the dedicated integration test and, if justified by a reproduced failure, the smallest adapter-local correction.
- Keep the live integration test separate from fixture/unit tests so the test runner cannot accidentally report a skipped live test as a pass.
- On a non-Windows host, the live test command must emit an explicit BLOCKED result and a non-zero exit code; it must never silently pass or skip.
- On Windows, the test must invoke the real adapter path.
- Use no fake adapters, placeholder return values, hard-coded observations, mocks, fixtures, or monkeypatches.
- Do not write synthetic data into the live case store to simulate a real event.

### Phase D — Execute and verify

- Run the dedicated integration test on the actual Windows host.
- Record exact command, start/end time with timezone, exit code, host OS/build, Python version, adapter/capability identifier, and a redacted result summary.
- Run selected adapter unit tests and directly related observation/provenance tests.
- Run the full regression suite and release contract checker after any implementation change.
- Inspect the diff and verify no unrelated files changed.
- Capture final branch/HEAD/status and stash state to prove preservation.

### Phase E — Report

Complete TASK_021_EVIDENCE_REPORT_TEMPLATE.md. Every assertion must be backed by observed output, source inspection, or an explicit NOT TESTED / BLOCKED classification. Do not leave TBD, TODO, PASS?, or invented sample values in the final report.

## 7. Acceptance criteria

Task 021 may be marked PASS only if all applicable items below pass:

- [ ] Actual local Windows host identity and environment recorded without sensitive identifiers.
- [ ] One existing read-only Windows adapter capability selected and source-traced.
- [ ] No admin elevation, network, cloud service, new dependency, or machine mutation required.
- [ ] Dedicated test invokes the actual adapter through its real public path.
- [ ] No mock, fixture, simulation, monkeypatch, canned response, or placeholder is used by the live test.
- [ ] Returned observation satisfies the existing typed schema and direct-observation provenance contract.
- [ ] is_live_telemetry() / equivalent classifies the real observation correctly.
- [ ] Success is not equated with system health.
- [ ] Related negative/failure-path unit tests remain green and no safety invariant is weakened.
- [ ] Dedicated live test passes on the actual Windows host with reproducible command/output evidence.
- [ ] Full established regression suite passes, with accurate module/test/skip/failure accounting.
- [ ] Release contract checker passes.
- [ ] Final diff contains only authorized, relevant changes.
- [ ] No branch, HEAD, index, working-tree, stash, or pre-existing user-change mutation occurred. The sole allowed remote read was the explicitly authorized `git fetch --no-tags origin main`, which may update only `FETCH_HEAD`.

If the test cannot run on an actual Windows host, classify Task 021 as BLOCKED, not PASS. If the capability does not exist or cannot safely execute, classify it as BLOCKED. If a genuine failure is found and not corrected within scope, classify as FAIL with evidence.

## 8. Completion and non-claims

A PASS means only that the selected Windows capability was exercised and validated on the named host under tested conditions. It does not prove:

- all Windows adapter capabilities work;
- Linux, Android, Docker, Kubernetes or MCP integrations work;
- broad device coverage;
- diagnostic accuracy on real incidents;
- repair safety in production;
- deployment, restart recovery, privacy, security or performance qualification of the entire product;
- KEN is production-ready.

Task 021 must not start Task 022 or expand into a generic production-readiness rewrite. Stop after the report and wait for review.

## 9. Final result

Use exactly one overall result:

- PASS — every applicable acceptance criterion passed with real evidence.
- FAIL — a reproduced defect or acceptance failure remains.
- BLOCKED — required host, capability, permission, or evidence is unavailable.
- NOT STARTED — preflight could not safely begin.

Never use COMPLETE as a substitute for a test result. Do not state production readiness.