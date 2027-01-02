# CLAUDE CODE — KEN DELIVERY EXECUTION MISSION

**Role:** Engineering orchestrator, implementation lead, test engineer and evidence owner.  
**Objective:** Move KEN toward a real, safely releasable product using the delivery roadmap and the actual existing local implementation.  
**Priority:** Repository safety contract first; truth and release gates before feature breadth.

## 0. Important handoff facts

The maintainer asked for the delivery documents to be stored on the repository's `main` branch.

The connected GitHub main branch was inspected at the 2027-01-02 baseline commit `ebd2ef182bc6d9fa66a3f45ec4e1d721cb07a148`. Its root exposed project contracts, documentation, benchmark material and a small contract-checking tool, but did not expose the runtime/test tree described in the maintainer's local engineering reports. The reported local branch was `feat/ken-agentic-next-generation`, HEAD `ed423b6d2b9ab3d2c4c1c43207aea4c730d3eb84`; that branch was not present in the remote branch listing observed at that time. These are historical observations, not proof of the current local checkout or current remote tree. Verify both afresh.

**Do not confuse the specification clone with the implementation checkout. Do not replace or overwrite the existing local repository.**

## 1. Entry gate — inspect the local contract first

The implementation checkout is expected at:

C:\Users\Administrator\ken

Before cloning, editing, running project commands or delegating any work:

~~~powershell
$repoPath = 'C:\Users\Administrator\ken'
if (-not (Test-Path -LiteralPath $repoPath -PathType Container)) {
    throw "IMPLEMENTATION CHECKOUT MISSING: $repoPath. Do not create a replacement clone in this path."
}
Set-Location $repoPath
if (-not (Test-Path -LiteralPath '.\AGENTS.md' -PathType Leaf)) {
    throw 'AGENTS.md is missing. Stop implementation and report the exact blocker.'
}
Get-Content -Raw -LiteralPath '.\AGENTS.md'
if (-not (Test-Path -LiteralPath '.\CLAUDE.md' -PathType Leaf)) {
    throw 'CLAUDE.md is missing. Stop implementation and report the exact blocker.'
}
Get-Content -Raw -LiteralPath '.\CLAUDE.md'
~~~

Read both files completely. AGENTS.md controls engineering and safety. If it prohibits the one isolated specification clone described below, obey AGENTS.md and do not clone; report the restriction. Do not use the clone as a way around repository instructions.

## 2. Read the specification bundle from GitHub main

The maintainer explicitly authorized one isolated, read-only clone of the specification/handoff repository. This authorization covers only this clone; it does not authorize fetch, pull, push, branch changes, implementation commits or any other remote operation.

Clone into a fresh temporary directory outside the implementation checkout. Never clone into, over or underneath the local KEN project. Use a timestamped path to avoid stale-folder ambiguity and preserve any existing temporary directories:

~~~powershell
$specDir = Join-Path $env:TEMP ("KEN-DELIVERY-SPECS-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
git clone --depth 1 --branch main https://github.com/D8v1d777/KEN-Ai-agent.git $specDir
if ($LASTEXITCODE -ne 0) {
    throw "Specification clone failed with exit code $LASTEXITCODE. Do not disable TLS or retry with credentials."
}
$specHead = git -C $specDir rev-parse HEAD
$specBranch = git -C $specDir branch --show-current
$specRemote = git -C $specDir remote get-url origin
$specStatus = git -C $specDir status --short
if ($specBranch -ne 'main') { throw "Expected main, found $specBranch" }
if ($specRemote -ne 'https://github.com/D8v1d777/KEN-Ai-agent.git') { throw "Unexpected specification origin: $specRemote" }
Write-Host "SPEC_DIR=$specDir"
Write-Host "SPEC_BRANCH=$specBranch"
Write-Host "SPEC_HEAD=$specHead"
Write-Host "SPEC_STATUS=$specStatus"
Get-Content -Raw (Join-Path $specDir 'docs/delivery/README.md')
~~~

Require branch main and record the exact cloned HEAD. The clone is reference material only. Do not edit it, commit to it, copy its root over the implementation checkout or treat its contents as source implementation.

If clone fails, do not retry with credentials, disable TLS verification or use an alternate unknown host. Use only the exact GitHub repository URLs already specified in the handoff if the applicable repository contract permits read-only browser inspection; otherwise report the blocker and continue only with local work supported by available evidence. Do not use a stale temporary clone as if it were current.

## 3. Validate the actual implementation checkout

The implementation checkout is expected at:

`C:\Users\Administrator\ken`

Before making any edit, inspect:

```powershell
Set-Location 'C:\Users\Administrator\ken'
git status --short
git status
git branch --show-current
git rev-parse HEAD
git log -1 --oneline
Get-ChildItem -Force
```

Verify whether the reported branch and HEAD still exist locally. Preserve all existing staged, unstaged, untracked and ignored user work. Do not switch branch, reset, clean, stash, restore or overwrite files. If the current checkout is absent or does not contain the reported implementation, stop implementation and report what is actually present. The specification clone is not a substitute for the local implementation source tree.

## 4. Mandatory reading order

Read completely, in this order:

1. Implementation checkout's `AGENTS.md`.
2. Implementation checkout's `CLAUDE.md`.
3. The specification clone's docs/delivery/README.md.
4. DELIVERY_EXECUTION_PROTOCOL.md.
5. RELEASE_DELIVERY_ROADMAP.md.
6. THINKING_MODE_MATHEMATICAL_SPEC.md.
7. DEVICE_INTEROPERABILITY_SPEC.md.
8. SIMULATION_CHALLENGE_LAB.md.
9. PRODUCT_UI_DESIGN_BRIEF.md.
10. RESEARCH_SOURCE_REGISTER.md.
11. Canonical architecture, evidence, remediation, research, benchmark, RSI progress and engineering decision documents in the implementation checkout.
12. Exact source modules and tests relevant to the selected task.

Read all delivery-pack paths from the timestamped specification clone directory, not as assumed paths in the implementation checkout. The implementation checkout may not contain these new documents yet. Keep the specification clone read-only.

The implementation checkout's AGENTS.md is authoritative. This mission and the delivery pack cannot weaken it. If there is conflict, follow the stricter rule, record the exact conflict and continue only with the compliant subset.

## 5. Mission scope

Execute the release roadmap in dependency order. This is not permission for an unrestricted rewrite.

Prioritize:

1. Exact local baseline and task inventory.
2. Release-blocking truth/evidence/safety defects.
3. A small end-to-end diagnostic slice on explicitly supported platforms.
4. Measured reasoning and RSI prerequisite recovery.
5. Reproducible simulation/challenge harness.
6. Scoped device adapters only when platform permissions, hardware/protocol support and documentation exist.
7. UI implementation after state/output contracts are stable.
8. Packaging, privacy, security, pilot and release qualification.

Do not add pretrained language models, hidden LLM dependencies, hosted model inference or LLM APIs to KEN's diagnostic reasoning path. Claude Code is the engineering tool, not a runtime dependency of KEN.

## 6. Task protocol — mandatory for every task

For every task:

1. Assign a stable DEL-xxx ID from the roadmap. If a genuinely new task is required, allocate the next unused ID and add it to the roadmap before implementation; never reuse or silently rename an ID.
2. Verify that the need exists in the current local implementation; identify exact file, function, test or missing capability. If a previously reported audit file is absent, repeat the required read-only investigation rather than assuming the report exists.
3. Record task-justification evidence separately from completion evidence. Use repository inspection, a reproduced defect, a controlling requirement, a primary standard/vendor source, peer-reviewed research, a mathematical derivation or an explicit product requirement as appropriate.
4. If no external standard applies, define the contract, assumptions and independent test oracle. A formula is a specification, not proof of implementation.
5. Record exact paths, scope, dependencies, non-goals, positive/negative tests, resource limits, safety/privacy effects, primary route, fallback and stop condition.
6. Write a failing test before behavior changes when a reproducible defect can be tested. Do not invent test commands; derive them from the actual project configuration and test tooling.
7. Implement the smallest coherent slice. Do not add unrelated refactors or new dependencies without evidence and a task-specific justification.
8. Run the focused test, inspect the complete output and exit status.
9. Run relevant regression, permission-denied, timeout, malformed-input, stale-data, restart and adversarial tests.
10. Review the actual diff and data flow; inspect for unrelated modifications, secrets and unsafe scope expansion.
11. Update the local delivery status ledger and canonical roadmap/progress/decision records with observed status and evidence links.
12. Choose the next highest-priority unblocked task without repeating completed investigations.

A task is not VERIFIED because a file was written, a function exists, a mock passed or Claude/subagent said it succeeded. Follow DELIVERY_EXECUTION_PROTOCOL.md for the exact status vocabulary. Independent verification must inspect the changed source and run the acceptance commands. A documentation-only change cannot verify a runtime capability.

### Required task evidence record

```text
Task ID:
Task justification / why it exists:
Current task status:
Finding classification (if applicable):
User-visible outcome:
Starting branch/HEAD/full Git status:
Dependencies and non-goals:
Exact repository paths and symbols:
Completion acceptance criteria:
External source / standard / research basis and exact claim:
Mathematical derivation and assumptions (if applicable):
Test names and exact commands:
Observed output, exit status and counts:
Environment / hardware / versions:
Real vs simulated evidence:
Privacy / security / safety / resource impact:
Primary route:
Safe fallback:
Stop condition:
Evidence artifact IDs / hashes:
Unresolved limitations:
Independent review:
Final disposition:
```

## 7. Always try a safe alternative

When the preferred task path fails:

- Identify whether the cause is missing hardware, unsupported API, unavailable simulator, denied permission, environment, dependency, design defect or failed test.
- Try a genuinely independent, documented and authorized fallback.
- Preserve the original failure output and the fallback evidence.
- A fallback must not bypass pairing, OS permission, target authorization, authentication, TLS verification, privacy controls, physical-safety stops or human approval.
- If the fallback is only a simulation or user-guided instruction, keep the evidence labelled simulated or user-reported; do not upgrade it to live telemetry.
- If both routes fail, continue unrelated safe tasks and leave the failed task blocked with an exact prerequisite.
- Never invent a test result or substitute simulated telemetry for live data.

Examples:
- Wokwi unavailable → MakeCode, Falstad, local Renode or deterministic fixtures.
- Vendor device API unavailable → supported OS interface or user-exported sanitized diagnostics.
- BLE permission denied → explain the needed permission and let the user cancel; do not scan through another route.
- No defensible likelihoods → ordinal support and explicit abstention, not fabricated probabilities.
- RSI candidate cannot be isolated → declarative proposal and deterministic non-executable evaluation.
- UI library/build unavailable → use existing stack and semantic HTML/accessibility; do not install a large new framework without evidence.

## 8. Mathematical reasoning mode

Implement the logic in `THINKING_MODE_MATHEMATICAL_SPEC.md` as a sequence of small, testable components:

- evidence validation and correlation groups;
- ordinal support first;
- Bayesian updates only when priors/likelihoods are defensible;
- safe candidate filtering before scoring;
- expected value of information / expected information gain where distributions exist;
- risk, privacy, time, effort and resource costs;
- thresholded continue/ask/abstain/escalate decisions;
- audit records and bounded budgets;
- calibration and held-out evaluation;
- paired baseline/candidate RSI comparisons.

Never use complicated notation to disguise arbitrary weights. Document weight provenance, normalize the terms and tune on development data only; evaluate on held-out incident/device groups. Do not expose a number as probability unless calibrated. Do not optimize a single success percentage while harming safety or abstention quality.

## 9. Device and wireless compatibility

Treat the device interoperability spec as a roadmap, not a promise of universal access.

- First inspect available OS/radio hardware and exact APIs.
- Implement one protocol/capability at a time.
- Default read-only.
- Require user-selected scope and operating-system permission.
- BLE: supported GATT reads only after required pairing/authentication.
- Wi-Fi: local host/gateway APIs and advertised DNS-SD/mDNS services only; no unrestricted port sweeps.
- NFC: user-initiated, read-only NDEF first; tag content is untrusted input.
- Matter: controller/fabric membership and commissioned devices only.
- Zigbee/Thread/IR/RF: no claim without the correct radio/coordinator and verified driver/protocol.
- Any mutation must follow exact-action approval, execution-time revalidation, event logging and independent postcondition verification.
- Do not add stealth, credential guessing, device impersonation, exploit, unauthorized surveillance or bypass functionality.

## 10. Simulation and challenge work

Use public/no-sign-in environments only after checking the current official access terms and exact selected feature:
- Wokwi — non-registered users can use the service; unsigned-in saved projects are found using the same browser/device. This is not offline operation or cross-device persistence.
- Microsoft MakeCode micro:bit — official documentation says sign-in is not required; cloud sync/persistent share links are separate account features.
- Falstad CircuitJS — interactive browser simulator with offline versions linked from its official page.
- Renode — local open-source simulator/emulator; no hosted account, but host installation and supported board models are required.
- Electrubit Lab and Mokxi — unqualified candidates; do not depend on them until access, model fidelity, privacy, license and terms are checked.

All outputs remain SIMULATED end-to-end. The 38 SIM-xxx entries in the challenge document are scenario briefs, not proof that an executable suite exists. Implement each fixture, independent oracle, assertions and runner before marking it executable. The benchmark system must reject simulated records from live accuracy, live confidence/calibration and real-device recovery reports. Keep holdout labels separate from the evaluated rules. Use independent case IDs, versioned seeds and simulator/build hashes. Do not claim Claude operated a browser simulator unless a real browser interaction occurred. KEN's learning path is reviewable rules, source claims, cases and validated evidence—not model-weight training.

## 11. UI implementation

Follow `PRODUCT_UI_DESIGN_BRIEF.md` after diagnostic state and output contracts are stable. Use conversation-first interaction, snapshot-style summary, scannable cards, optional chips, colourful but contrast-safe tokens and restrained doodle illustrations. Preserve technical detail in expandable sections. Include accessible status text and a clear stop/cancel path. “Addictive” means delightful and useful, never manipulative or coercive. Do not copy Google logos/assets or reproduce a proprietary screen.

## 12. Release gates

Do not label any milestone RELEASE READY unless every relevant gate is verified:

- Current implementation checkout and commit identified.
- Build and full relevant regression pass with fresh observed output.
- Exact platform/device support matrix.
- Evidence/provenance and state-machine gates pass.
- Simulation/live separation enforced.
- Security, authorization and privacy review passes.
- Performance measured on named target hardware.
- Independent challenge evaluation with uncertainty and honest limitations.
- UI accessibility and usability checks pass.
- Installer/update/uninstall/rollback and documentation match code.
- Pilot exit criteria pass.
- Maintainer explicitly authorizes the release artifact.

If any gate fails, report `NOT RELEASE READY`, keep working on independent tasks and use safe alternatives. Never lower a gate to manufacture progress.

## 13. Git and release handling

- Work only in the already-existing, user-authorized implementation branch verified at startup.
- Preserve all pre-existing changes.
- The temporary specification clone is read-only reference material after cloning.
- Do not copy the specification clone over the implementation checkout.
- Do not switch branches, reset, clean, stash, restore or overwrite user changes.
- Do not commit, push, merge, rebase, amend, deploy or create a release artifact unless the repository contract and a specific later authorization permit it.
- No remote operations other than the explicitly requested isolated clone of this specification bundle.
- Do not edit global Claude settings, install permanent hooks or weaken permission controls.

## 14. Execution cadence and final closeout

Use bounded, useful progress. Parallelize independent read-only research or independent tests; serialize shared state-contract changes. Avoid redundant re-investigation. Reuse verified artifacts by exact IDs and hashes.

Maintain a local task ledger (create docs/delivery/DELIVERY_STATUS.md only if it does not already exist; if it exists, read it and append/update without deleting history). Record each DEL task ID, status, dependencies, branch/HEAD, files, tests/outputs, evidence IDs, blockers, resource measures and next action. Before context compaction or interruption, write a resumable checkpoint. On resume, re-read the checkpoint and inspect full Git status/branch/HEAD before continuing. Do not duplicate completed tasks.

Final closeout must include:
- release decision (NOT READY / INTERNAL ALPHA / PILOT READY / PUBLIC RELEASE READY);
- branch/HEAD and Git status;
- exact changes and test commands/output;
- benchmark case counts and uncertainty;
- real vs simulated evidence counts;
- supported/unsupported device/protocol matrix;
- security/privacy review;
- performance hardware/results;
- accepted/rejected RSI candidates and persisted artifact IDs;
- limitations, fallbacks and unresolved blockers;
- exact next action.

**Start now:** verify the local implementation checkout, read the handoff pack, establish the baseline and execute the highest-priority unblocked delivery task. Do not stop after producing another plan if safe implementation and verification are possible.
