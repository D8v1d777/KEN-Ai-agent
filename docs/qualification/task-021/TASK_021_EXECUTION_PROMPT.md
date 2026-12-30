# Claude Code Execution Prompt — Task 021

You are executing Task 021 — Windows Adapter Live Integration Qualification. The authoritative task specification is in `docs/qualification/task-021/` on the repository's `main` branch. You must acquire only those task files, then perform all KEN work on the existing local feature branch.

## A. Acquire the task packet from main — one authorized fetch only

1. Start in the existing KEN repository, expected path `C:\Users\Administrator\ken`. Do not clone a second repository.
2. Record the current branch, HEAD, status and stash list before any network operation.
3. Verify the active branch is exactly `feat/ken-agentic-next-generation`. If not, stop.
4. Confirm the configured remote named `origin` points to `D8v1d777/KEN-Ai-agent`. Validate without printing any embedded credentials or tokens.
5. The operator explicitly authorizes one remote read for this task only:
   `git fetch --no-tags origin main`
6. Do not fetch any other ref. Do not pull, clone, merge, cherry-pick, rebase, checkout or switch branches.
7. Confirm the fetch did not change the current branch, HEAD, index, working tree, stash or any branch ref; only FETCH_HEAD may be updated.
8. Extract only `docs/qualification/task-021/` from FETCH_HEAD into a separate staging directory outside the KEN working tree. Use `git archive` against FETCH_HEAD. Do not extract anything into the KEN source directory.
9. Verify all SHA-256 values in `TASK_021_SHA256SUMS.txt`. Read every task document completely.

If the fetch is blocked, fails, or the remote cannot be safely confirmed, stop with BLOCKED and request a local packet transfer. Do not retry using curl, wget, browser automation, scripts, another remote, clone, partial fetch tricks or smaller network requests. No workaround is authorized.

## B. Source-of-truth and precedence

1. Local KEN `AGENTS.md` controls engineering and safety.
2. Local `CLAUDE.md` is supplemental and cannot weaken AGENTS.md.
3. The fetched `TASK_021_SPEC.md` defines task scope and acceptance criteria.
4. `TASK_021_ACCEPTANCE_MATRIX.md` controls evidence classification.
5. `TASK_021_EVIDENCE_REPORT_TEMPLATE.md` defines the final report.
6. This prompt is an execution aid only. Follow the stricter rule if documents conflict.

The fetched task packet is documentation only. The KEN code workspace remains the existing local repository on `feat/ken-agentic-next-generation`.

## C. Hard scope restrictions

- Preserve the feature branch, HEAD, index, all pre-existing modified/untracked files and stash state.
- No branch switch, stage, commit, push, pull, merge, cherry-pick, rebase, worktree, reset, clean, stash, restore or discard.
- The only authorized remote operation is the single `git fetch --no-tags origin main` above, solely to read the task files; no other remote operations.
- Do not modify unrelated architecture, core orchestration, schemas, reasoning, RSI, MCP, repair, approval, storage or security policy.
- No new dependencies, admin elevation, cloud, external network requirement, machine mutation or credential access.
- No mocks, fixtures, simulations, monkeypatches, canned output, fake observations or placeholders as live evidence.
- Do not invent capability names, APIs, expected output, source lines, command results or test counts.
- Do not begin Task 022.

## D. Execute Task 021

1. Read local AGENTS.md and CLAUDE.md completely and follow their required reading order.
2. Establish an honest local baseline and preserve all existing changes.
3. Inspect the actual Windows adapter, actual public invocation path, typed observation schema, provenance rules and related tests.
4. Select exactly one already-implemented, read-only Windows capability that runs on the real local Windows host without elevation or network.
5. If no such capability exists, stop BLOCKED. Do not add a capability.
6. Design the live test and evidence assertions before editing.
7. Add one dedicated integration test calling the real adapter path without mocks/fixtures/monkeypatches.
8. Modify adapter code only if a concrete failing test demonstrates a defect and the smallest fix stays within Task 021's allowed scope.
9. Run the live test on the actual Windows host; if not possible, report BLOCKED.
10. Run selected unit/provenance tests, full regression and release-contract checker. Capture complete outputs and exit codes; reconcile all counts.
11. Inspect the diff and prove all pre-existing user changes and Git state remain intact.

Follow TASK_021_SPEC.md and the acceptance matrix exactly.

## E. Anti-fabrication rule

A test result exists only if the command was actually executed and its output/exit code observed. An observation exists only if the real adapter returned it from the real Windows host. A passing unit test is not live evidence. A planned test is not a passed test. Missing evidence is NOT TESTED or BLOCKED.

Never make up code, observations, measurements, command output, source references, test totals or pass claims. If something cannot be established, say so plainly.

## F. Stop condition

Complete the evidence report and stop. Do not start another task. Do not claim whole-product production readiness.