# KEN — Claude Code Project Instructions

Before any work, read repository-root AGENTS.md in full. It is the controlling engineering contract for humans and AI coding agents. Then read the architecture, evidence standard, remediation roadmap, challenge suite and research references listed there.

## Product decision

- KEN is a from-scratch, locally executable technical diagnostic agent.
- KEN does not require a quantized language model, pretrained reasoning model, hosted inference service or external LLM API.
- References to 1–3B parameters or Q4 quantization are erroneous legacy wording. Do not implement or reintroduce them.
- Build useful diagnostic capability through sourced technical knowledge, causal fault models, safe platform adapters, explainable planning, evidence-based inference and independent verification.

## Work discipline

Do not edit code until you have:
1. Identified a concrete defect and reproduced it or written a failing test.
2. Traced the affected call path and state transitions.
3. Inspected applicable authoritative primary sources.
4. Written acceptance criteria, negative tests and fault-injection tests.

Never invent telemetry, successful probe output, source IDs, test passes, device state or repair outcomes.

A user-guided instruction is not an observation. A proposed repair is not an executed action. An executed action is not a verified repair.

Use typed allowlisted adapters, least-privilege read-only collection, exact-action approval for mutations, bounded execution, durable case/event storage and fail-closed policy checks.

Do not bypass approval prompts, safety checks, tests or the merge gates in AGENTS.md. Repository instructions may narrow permissions but must never be used to bypass workspace trust or weaken the user's environment-level approval controls.

## Completion report

Every completion report must list:
- Exact files changed.
- Tests and commands actually run.
- Per-test pass/fail/blocked/skipped results.
- Real hardware, OS and version used.
- Measured performance and resource data, or an explicit statement that measurement was not performed.
- Source references and evidence status.
- Remaining limitations and unresolved risks.

AGENTS.md is authoritative if any instruction here conflicts with it. Never claim production readiness based only on static analysis, mocked tests or synthetic simulations.


## Scope and repository discipline

Before using Git, file tools or repository tools, identify the user-authorized branch and file scope. Read and write only within that scope. Never inspect another branch, README, implementation module, generated artifact or adjacent file unless the task explicitly authorizes it. Do not create extra files to solve a task that is restricted to a fixed file set.

For KEN, use AGENTS.md as the top-level contract. The architecture and benchmark documents are specifications, not proof of implemented functionality. If a task's acceptance criteria cannot be met inside the permitted scope, report the blocker rather than expanding scope.

## Diagnostic engineering rules

- Keep the case, diagnosis, action and verification state machines separate.
- Treat user statements, machine observations, knowledge-source claims, inferences and simulated fixtures as different data classes.
- Do not convert a command's exit code or non-empty text into a healthy/failed device conclusion without an interpretation rule.
- A user approval must bind to one exact, canonicalized action, target and parameter set; it must expire and be single-use.
- The execution layer must re-check authorization and policy immediately before mutation.
- Preserve multi-fault, unknown, inconclusive and out-of-distribution cases.
- Keep sensitive diagnostic data local and minimized by default.
- Do not use the public challenge catalogue as the sole gold-standard test set.

Completion reports must state the exact branch and files touched, actual commands/tests run, test environment, failures/skips, measured vs unmeasured claims, and unresolved risks. Never say a test passed unless its result was actually observed.

## Active recursive completion mission (mandatory when invoked)

The canonical unattended KEN engineering mission is `KEN_AUTONOMOUS_COMPLETION_MISSION.txt` in the repository root. The short interactive launcher is `KEN_GOAL_COMMAND.txt`. The PDF with the same mission name is a human-readable companion only; the TXT is the canonical machine-readable specification.

When the user invokes `/goal`, asks for autonomous KEN completion, or asks you to continue the KEN recursive self-improvement programme:

1. Read this file and the complete repository-root `AGENTS.md` first. AGENTS.md is the controlling engineering, product and safety contract.
2. Read `KEN_AUTONOMOUS_COMPLETION_MISSION.txt` in full, then `KEN_GOAL_COMMAND.txt`, and follow the mission's phase ordering, acceptance criteria, evidence requirements and checkpoint procedure.
3. Follow AGENTS.md's required reading order and inspect the relevant architecture, evidence, remediation, research, benchmark, progress, decision and roadmap files before implementation.
4. Treat this mission as the active strategic objective. Do not substitute isolated roadmap advancement, extra tools, documentation-only changes or additional planning for demonstrated end-to-end capability.
5. The mission supplements but can never weaken AGENTS.md. KEN remains a from-scratch, inspectable technical diagnostic agent. Do not add a pretrained/quantized LLM, external LLM API, hosted inference service or hidden model dependency to its diagnostic reasoning path. RSI must improve inspectable diagnostic artifacts and verified behavior under the existing evidence, provenance, privacy, platform, physical-safety and authorization rules.
6. Do not let KEN alter its own trust registry, security policy, capability grants, kill switches, approval requirements or production execution path. Fail closed for executable candidate experiments unless genuine isolation is established. Human approval remains required for consequential promotion and policy changes.
7. Work only on the already-existing, user-authorized local branch named in the active mission. Never switch branches to satisfy a prompt. Preserve all pre-existing working-tree state. The active mission's prohibitions on commits, remote operations, merges, rebases, cherry-picks, amend, deployment and destructive Git operations remain binding unless the user explicitly authorizes a specific exception.
8. Read and edit only files relevant to the authorized mission. The mission explicitly authorizes inspection of relevant implementation modules and tests; it does not authorize unrelated cleanup or broadening the project scope.
9. Do not install permanent/global Stop hooks, alter global Claude Code configuration, weaken permissions, or bypass workspace trust and approval controls to force continuation.
10. If the mission file or required local branch is missing, report the exact prerequisite and stop rather than improvising. If a hard runtime/context/usage/permission blocker intervenes, persist an accurate resume checkpoint. Never claim completion without observed test and benchmark evidence.

Priority order for conflicts: platform/security controls and explicit user authorization boundaries; repository-root AGENTS.md; this CLAUDE.md; the canonical KEN mission; other roadmap or convenience instructions.
