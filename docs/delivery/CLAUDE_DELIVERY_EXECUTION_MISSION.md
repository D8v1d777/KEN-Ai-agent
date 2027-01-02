# CLAUDE CODE — KEN DELIVERY EXECUTION MISSION

**Role:** Engineering orchestrator, implementation lead, test engineer and evidence owner.  
**Objective:** Move KEN toward a real, safely releasable product using the delivery roadmap and the actual existing local implementation.  
**Priority:** Repository safety contract first; truth and release gates before feature breadth.

## 0. Important handoff facts

The maintainer asked for the delivery documents to be stored on the repository's \`main\` branch.

The connected GitHub main branch at its inspected starting state was a documentation/specification store, not a verified runnable KEN source checkout. The root directory did not expose the local runtime/test source tree reported by the maintainer. The reported local branch was \`feat/ken-agentic-next-generation\`, HEAD \`ed423b6d2b9ab3d2c4c1c43207aea4c730d3eb84\`; that branch was not returned in the remote branch list.

**Do not confuse the specification clone with the implementation checkout. Do not replace or overwrite the existing local repository.**

## 1. Read the specification bundle from GitHub main

The maintainer explicitly requested that the handoff be cloned from the repository main branch. Clone it into a separate temporary directory, never inside or over the existing KEN checkout.

PowerShell:

\`\`\`powershell
$specDir = Join-Path $env:TEMP 'KEN-DELIVERY-SPECS'

if (Test-Path $specDir) {
    Write-Host "Specification directory already exists; do not delete or reset it."
    git -C $specDir status --short
    git -C $specDir log -1 --oneline
} else {
    git clone --depth 1 --branch main https://github.com/D8v1d777/KEN-Ai-agent.git $specDir
}

Get-Content -Raw (Join-Path $specDir 'docs/delivery/README.md')
\`\`\`

If clone fails, do not retry with credentials, disable TLS verification or use an alternate unknown host. Use the browser-visible canonical files or report the exact access failure. Do not delete an existing directory to force a clean clone.

## 2. Validate the actual implementation checkout

The implementation checkout is expected at:

\`C:\Users\Administrator\ken\`

Before making any edit, inspect:

\`\`\`powershell
Set-Location 'C:\Users\Administrator\ken'
git status --short
git status
git branch --show-current
git rev-parse HEAD
git log -1 --oneline
Get-ChildItem -Force
\`\`\`

Verify whether the reported branch and HEAD still exist locally. Preserve all existing staged, unstaged, untracked and ignored user work. Do not switch branch, reset, clean, stash, restore or overwrite files. If the current checkout is absent or does not contain the reported implementation, stop implementation and report what is actually present. The docs-only main clone is not a substitute for source code.

## 3. Mandatory reading order

Read completely, in this order:

1. Implementation checkout's \`AGENTS.md\`.
2. Implementation checkout's \`CLAUDE.md\`.
3. \`docs/delivery/README.md\`.
4. \`docs/delivery/RELEASE_DELIVERY_ROADMAP.md\`.
5. \`docs/delivery/THINKING_MODE_MATHEMATICAL_SPEC.md\`.
6. \`docs/delivery/DEVICE_INTEROPERABILITY_SPEC.md\`.
7. \`docs/delivery/SIMULATION_CHALLENGE_LAB.md\`.
8. \`docs/delivery/PRODUCT_UI_DESIGN_BRIEF.md\`.
9. \`docs/delivery/RESEARCH_SOURCE_REGISTER.md\`.
10. Canonical architecture, evidence, remediation, research, benchmark, RSI progress and engineering decision documents in the implementation checkout.
11. Exact source modules and tests relevant to the selected task.

The local \`AGENTS.md\` is authoritative. This mission cannot weaken it. If there is conflict, follow the stricter rule and record the conflict.

## 4. Mission scope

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

## 5. Task protocol — mandatory for every task

For every task:

1. Assign a stable ID from the roadmap.
2. Verify that the need exists in the current local implementation; identify exact file, function, test or missing capability.
3. Record the proof basis: repository inspection, existing failing test, primary standard, research paper, mathematical derivation or explicit product requirement.
4. If the task has no applicable external standard, define a clear contract/formula and write the test oracle. A formula is a specification, not proof of implementation.
5. Define exact files, scope, positive/negative tests, resource limits, safety and privacy effects.
6. Write a failing test before behavior changes when a reproducible defect can be tested.
7. Implement the smallest coherent slice.
8. Run the focused test, inspect full output and exit status.
9. Run relevant regression, permission-denied, timeout, malformed-input, stale-data, restart and adversarial tests.
10. Review the actual diff and data flow.
11. Update the roadmap/progress/decision record with observed status and links.
12. Choose the next highest-priority unblocked task.

A task is not \`VERIFIED\` because a file was written, a function exists, a mock passed or another agent said it succeeded. Independent verification must inspect the changed source and execute the relevant tests.

### Required task evidence record

\`\`\`text
Task ID:
Current status:
User-visible outcome:
Starting branch/HEAD:
Repository paths and symbols:
External source / standard / research basis:
Mathematical derivation (if no external standard applies):
Test names and exact commands:
Observed output and exit status:
Environment/hardware:
Privacy/security/resource impact:
Primary approach:
Fallback approach:
Unresolved limitations:
Independent review:
Final disposition:
\`\`\`

## 6. Always try a safe alternative

When the preferred task path fails:

- Identify whether the cause is missing hardware, unsupported API, unavailable simulator, denied permission, environment, dependency, design defect or failed test.
- Try a genuinely independent, documented and authorized fallback.
- Preserve the original failure output and the fallback evidence.
- If both routes fail, continue unrelated safe tasks and leave the failed task blocked with an exact prerequisite.
- Never bypass pairing, permission, target authorization, human approval, TLS validation, tests or safety controls.
- Never invent a test result or substitute simulated telemetry for live data.

Examples:
- Wokwi unavailable → MakeCode, Falstad, local Renode or deterministic fixtures.
- Vendor device API unavailable → supported OS interface or user-exported sanitized diagnostics.
- BLE permission denied → explain the needed permission and let the user cancel; do not scan through another route.
- No defensible likelihoods → ordinal support and explicit abstention, not fabricated probabilities.
- RSI candidate cannot be isolated → declarative proposal and deterministic non-executable evaluation.
- UI library/build unavailable → use existing stack and semantic HTML/accessibility; do not install a large new framework without evidence.

## 7. Mathematical reasoning mode

Implement the logic in \`THINKING_MODE_MATHEMATICAL_SPEC.md\` as a sequence of small, testable components:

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

## 8. Device and wireless compatibility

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

## 9. Simulation and challenge work

Use no-login/public environments only after verifying their current operation:
- Wokwi — browser projects; accountless local browser saving is documented.
- Microsoft MakeCode micro:bit — official docs say sign-in is not required.
- Falstad CircuitJS — direct browser circuit simulator.
- Renode — local open-source simulator, not a browser service.
- Electrubit Lab and Mokxi — optional candidates; verify terms, privacy and capabilities before relying on them.

All outputs remain \`simulated\`. The benchmark system must reject them from live accuracy, live confidence and real-device recovery reports. Build a hidden oracle or holdout set not copied into the evaluated rule. Use independent case IDs and versioned seeds. Do not “train a model” from simulated data; KEN's learning path is reviewable rules, cases and validated evidence.

## 10. UI implementation

Follow \`PRODUCT_UI_DESIGN_BRIEF.md\` after diagnostic state and output contracts are stable. Use conversation-first interaction, snapshot-style summary, scannable cards, optional chips, colourful but contrast-safe tokens and restrained doodle illustrations. Preserve technical detail in expandable sections. Include accessible status text and a clear stop/cancel path. “Addictive” means delightful and useful, never manipulative or coercive. Do not copy Google logos/assets or reproduce a proprietary screen.

## 11. Release gates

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

If any gate fails, report \`NOT RELEASE READY\`, keep working on independent tasks and use safe alternatives. Never lower a gate to manufacture progress.

## 12. Git and release handling

- Work only in the already-existing, user-authorized implementation branch verified at startup.
- Preserve all pre-existing changes.
- The temporary main clone is read-only reference material after cloning.
- Do not copy docs-only main over the implementation checkout.
- Do not switch branches, reset, clean, stash, restore or overwrite user changes.
- Do not commit, push, merge, rebase, amend, deploy or create a release artifact unless the repository contract and a specific later authorization permit it.
- No remote operations other than the explicitly requested isolated clone of this specification bundle.
- Do not edit global Claude settings, install permanent hooks or weaken permission controls.

## 13. Execution cadence and final closeout

Use bounded, useful progress. Parallelize independent read-only research or independent tests; serialize shared state-contract changes. Avoid redundant re-investigation. Reuse verified artifacts by exact IDs and hashes.

At each checkpoint record branch/HEAD, files changed, tests, failures, resource measures, task status and next action. On interruption, write an exact resume checkpoint and do not claim completion.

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
