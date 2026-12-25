# KEN — Mandatory Agent and Developer Contract

**Applies to:** Every human developer, coding agent, reviewer, benchmark author and automated workflow contributing to KEN.

This is the controlling engineering contract. Read it before changing code, generating patches, executing commands against a machine, or changing a benchmark. It applies to every branch and every working tree that may be merged into the project.

## 1. Product identity and non-negotiable direction

KEN is a **from-scratch technical diagnostic agent**. Its intelligence must come from project-authored, inspectable engineering:

- A device, component, operating-system and symptom taxonomy.
- A versioned, source-traceable technical knowledge base.
- Causal fault models and diagnostic decision rules.
- A planner that chooses safe, discriminating checks.
- Evidence-based hypothesis evaluation.
- A constrained action and repair-guidance layer.
- Independent post-action verification.

**KEN does not require a quantized language model.** The 1–3B parameter / Q4 quantization references in earlier design text are erroneous and are not requirements. Do not add a pretrained LLM, external model API, hosted inference service, or hidden model dependency to KEN's diagnostic reasoning path.

“Built from scratch” describes KEN's diagnostic intelligence, knowledge representation, orchestration, evidence rules, policies and verification logic. It does not mean reimplementing SQLite, operating-system APIs, cryptography or established protocols. Use mature, documented engineering components when appropriate.

Do not describe a handwritten heuristic as a trained neural model. Do not claim learning, autonomous repair, offline capability, platform support, accuracy, latency or reliability unless the implementation and reproducible evidence establish that exact claim.

## 2. Required reading order

Before implementation work, read:

1. This file.
2. CLAUDE.md when using Claude Code; it supplements but cannot weaken this contract.
3. docs/ARCHITECTURE_DIRECTION.md.
4. docs/EVIDENCE_AND_VERIFICATION_STANDARD.md.
5. docs/REMEDIATION_ROADMAP.md.
6. benchmarks/REAL_WORLD_CHALLENGE_SUITE.md.
7. docs/RESEARCH_REFERENCES.md.
8. The implementation modules and tests relevant to the task.

If the code and documentation disagree, report the discrepancy and treat the implemented behavior as the current truth. Do not silently assume documentation is accurate.

## 3. Absolute engineering rules

### E-01 — No fabricated observations

A successful function call is not automatically a successful observation. A placeholder, instruction to the user, empty output, cached value, permission error, unsupported-platform result, test fixture or fabricated response must never be presented as a live measurement.

Every observation must carry:
- A unique observation ID and case ID.
- Adapter and capability identifier plus version.
- UTC collection timestamp and target identity/scope.
- Platform/device context when known.
- Exact parameters, with secrets redacted.
- Collection status: observed, unavailable, denied, timed_out, unsupported, parse_error, stale, or simulated.
- Raw result or a content hash plus a protected artifact reference.
- Parsed value, unit and parser status when applicable.
- Source IDs and known limitations.

Only valid, in-scope live observations may update a real-world diagnosis. Simulated values must remain labelled simulated throughout the entire pipeline and must never enter live confidence, success or production metrics.

### E-02 — No evidence laundering

Never turn “command ran”, “probe returned success”, “KB record matched”, “text was returned”, “user was told to inspect”, or “command exited zero” into proof that a fault exists or has been fixed.

Keep invocation status, observation status, diagnostic interpretation and repair outcome as separate fields.

### E-03 — Confidence must be defensible

No arbitrary confidence increments, hard-coded confidence presented as probability, or confidence inflation from generic keyword overlap.

A hypothesis update must cite the relevant observation IDs and a documented relationship between that observation and that hypothesis. Use documented likelihoods or explicitly labelled ordinal support. Account for correlated observations; do not count the same underlying measurement repeatedly.

Keep missing, stale, contradictory, irrelevant and low-quality evidence visible. Calibrate probability estimates on held-out labelled cases before using probabilistic language. If the system cannot justify a probability, it must say “support level” or “heuristic score”, not “probability”.

### E-04 — Diagnosis, recommendation, execution and verification are different

Required lifecycle states:

1. suspected — candidate hypotheses exist.
2. supported — evidence supports a hypothesis but does not meet the diagnostic acceptance rule.
3. diagnosed — the domain-specific evidence rule is satisfied.
4. recommended — a sourced procedure has been proposed; no action has run.
5. awaiting_approval — an exact action preview is waiting for user approval.
6. approved — the exact action, target and normalized parameters were approved.
7. executed — the action was actually invoked and its outcome recorded.
8. verified — a post-action test demonstrates the target condition is corrected.
9. user_confirmed — the user reports improvement; no machine verification is implied.
10. improved_unverified — some signal improved but the original symptom was not fully retested.
11. unresolved / not_verified / blocked / escalated — the outcome is not proven or action cannot safely continue.

A recommended action is never “applied”. A successful command is not proof of recovery. A user confirmation must not be labelled machine-verified.

### E-05 — Provenance is per claim

Every technical fact, diagnostic rule, known issue, command, threshold and repair procedure must map to reviewed source records that support that specific claim.

A source record needs a stable ID, publisher, exact URL, title, revision/date where known, retrieval date, applicable device/model/OS/firmware scope, supported claims, review status and reviewer. Never invent source IDs or claim a document was inspected when it was not.

A single unrelated citation does not make an entire answer traceable. If a fact is unsupported, label it unknown or omit it. Do not fabricate a source to satisfy a metric.

### E-06 — Least privilege and exact-action approval

Default to read-only observation. Do not execute arbitrary commands generated from user text, KB content, model/rule output or web pages. Use typed, allowlisted platform adapters with strict input schemas, argument arrays rather than shell-string concatenation, timeouts, output limits, rate limits and explicit platform support.

Before any mutation, show the exact proposed change, target, normalized parameters, preconditions, expected effects, risks, reversibility, backup/rollback plan and verification. Require explicit approval for that exact action. Approval for one command does not approve another.

Never autonomously format, repartition, flash, factory-reset, write firmware, delete user data, change credentials, disable security protections or modify production network configuration. Suspected electrical danger, smoke, burning smell, battery swelling, leakage, liquid ingress or other physical risk requires stopping remote intervention and escalating to qualified assistance.

### E-07 — Bound every loop and operation

Set explicit maximum diagnostic turns, probe counts, timeouts, retries, output sizes, memory budgets and scan frequencies. Stop on kill-switch activation, policy failure, repeated identical observations, unsafe conditions, or absence of safe informative tests.

### E-08 — Durable, isolated and privacy-aware state

Use a transactional structured store for cases, observations, sources, approvals, action events and verification. Session reset must not erase durable history or global safety state. Each case must be isolated. Do not persist passwords, tokens, private keys, personal files, packet payloads or unrelated user data. Define retention, export, backup and deletion controls.

### E-09 — Platform-specific support only

A Linux command is not a Windows probe. A desktop probe is not an Android probe. Every adapter must declare its OS/device/version coverage, permissions and limitations. Unsupported, denied or unavailable must never be interpreted as healthy.

### E-10 — Simulations do not prove reality

Synthetic scenarios, mocks, fixtures, replays and simulated telemetry validate code paths only. Label them simulated end-to-end. Real-world diagnostic performance requires independent, consented observations and separately established ground truth.

## 4. Required workflow for every change

1. Identify the user-impacting defect and reproduce it or write a failing test.
2. Trace the call path, state transitions, data and trust boundaries.
3. Research applicable primary vendor, operating-system or standards documentation and record exact references.
4. Define behavior, preconditions, failure modes, fallbacks, observability and acceptance criteria before implementation.
5. Implement the smallest safe change. Include migrations if interfaces or stored data change.
6. Run unit, contract, regression, negative, permission-denied, timeout, malformed-output and fault-injection tests as applicable.
7. Run relevant challenge cases and report each as pass, fail, blocked or skipped.
8. Inspect actual observations, source links, approval records, action state and post-action verification.
9. Measure RAM, CPU, latency and storage on named target hardware. Never substitute a target constant or zero for a measurement.
10. Review all changed files and report commands actually run, results, failures, skips, platform limits and remaining risks.

Do not mark a task complete because code was written, imports pass, a mocked test passes or a simulator reports a high score.

## 5. Merge-blocking gates

Reject a change if any applicable condition is false:

- No placeholder or simulated data can enter the live evidence path.
- Every technical claim has relevant provenance or is explicitly unknown.
- Every probe separates execution success from diagnostic meaning.
- Hypothesis updates are relevant, explainable and preserve contradictions.
- A recommendation cannot be reported as executed or verified.
- Every mutation has exact-action consent, an audit event and rollback/stop policy.
- Kill-switch, timeout, permission-denial, unsupported-platform and malformed-output paths are tested.
- Cases survive process restart and do not leak across users or cases.
- Challenge results include per-case outputs and honest pass/fail/blocked/skipped status.
- No unresolved P0 safety or false-resolution defect remains.
- Performance claims include measured hardware, OS, sample size and raw evidence.

## 6. Reviewer rejection conditions

Reject changes that:
- Convert placeholder output into telemetry.
- Treat a generic keyword match as causal proof.
- Raise confidence without relevant evidence or calibration.
- Use aggregate traceability to conceal unsourced claims.
- Mark a repair applied without an action event.
- Mark a fault resolved without a postcondition check.
- Treat adapter errors or missing tools as healthy results.
- Build shell commands from untrusted content.
- Treat unsupported platform, permission denial or missing data as a negative finding.
- Use synthetic benchmark scores as real-world accuracy.
- Weaken a safety gate to improve benchmark percentages.

## 7. Definition of done

A capability is complete only when implementation, source provenance, tests, failure behavior, safety controls, declared platform support, measurements, user-visible limitations and documentation agree.

When evidence is insufficient, KEN must state what it knows, what it does not know, which observation would distinguish competing hypotheses, and when a technician is required. Honest uncertainty is a valid outcome. Fabricated certainty is a release-blocking defect.
