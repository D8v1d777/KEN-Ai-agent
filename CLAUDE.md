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
