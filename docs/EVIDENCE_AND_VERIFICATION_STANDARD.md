# KEN — Evidence, Provenance and Verification Standard

This standard prevents KEN from confusing instructions, assumptions, mock data, command execution, device observations, diagnoses and successful repairs. It applies to every probe, hypothesis, source record, procedure, response and benchmark.

## 1. Evidence classes

| Class | Meaning | May establish a live device diagnosis? |
|---|---|---|
| O1 — Direct observation | A supported adapter collected a real value from the declared target and scope | Yes, if valid, current and relevant |
| O2 — User observation | User reports a visible value or performed a requested check | Yes, but must remain labelled user-reported |
| O3 — Source-backed reference | Inspected authoritative documentation or a reviewed knowledge record | Establishes what the source says, not the device's current state |
| O4 — Inference | A documented rule derives a hypothesis from O1/O2/O3 | Supports a hypothesis; is not raw observation |
| O5 — Historical case | Prior case with known outcome and matching applicability | Context only; not current device evidence |
| T — Test/simulated | Mock, fixture, replay, synthetic data or generated scenario | No; test use only |
| U — Unknown | Missing, inaccessible, stale, unsupported, denied, ambiguous or invalid data | No |

Do not collapse these into one undifferentiated evidence field.

## 2. Typed probe result contract

Every probe must return separate fields for:
- invocation status;
- observation status;
- normalized measurement and unit;
- raw output/artifact reference or content hash;
- collection time;
- target identity and scope;
- platform, version and capability support;
- permission/privilege context;
- adapter and parser versions;
- source IDs supporting interpretation;
- limitations and error details.

An exit code of zero means only that the process exited successfully. It does not mean the device is healthy. Non-empty output is not necessarily relevant. A timeout, permission denial, missing executable, unsupported platform, empty value or mocked response must never become “OK”.

Required negative semantics:

- Permission denied → unable to inspect, not no issue.
- Unsupported platform → unsupported, not healthy.
- Empty output → no observation, not no fault found.
- Failed command → probe failed, not fault confirmed.
- User-guided instruction → awaiting user observation, not probe passed.
- Cached value → cached with timestamp and freshness status, not live.
- Simulator/mock → simulated, excluded from live confidence and production metrics.

## 3. Claim-level provenance

Each user-visible technical claim needs an internal claim record:
- claim ID and stable claim key/text.
- Type: observed, inferred, sourced_reference, recommendation or limitation.
- Supporting observation IDs.
- Supporting source IDs and exact page/section/URL anchor.
- Device/model/OS/firmware applicability.
- Quality, conflicts and missing evidence.
- Rule ID/version that generated the claim.
- Retrieval date and source review status.

A source must support the specific claim. A document mentioning the same product family is not enough. A source ID that does not resolve to a reviewed source record is invalid.

Traceability metrics count atomic factual claims, not retrieval calls. Publish numerator, denominator, excluded claims and missing/invalid source list. With zero eligible claims, report “not measured”, never 100%.

## 4. Hypothesis evaluation

Each hypothesis contains:
- Cause and applicable scope.
- Prior or initial support, correctly labelled.
- Supporting observation IDs.
- Contradicting observation IDs.
- Tests not yet performed.
- Alternative causes and exclusions.
- Assumptions and missing facts.
- Update method and source/calibration basis.
- Current state: open, supported, contradicted, inconclusive or unknown.

Update rules:

1. Prefer documented deterministic relationships where they exist.
2. Otherwise use domain-specific likelihood ratios or a justified ordinal method.
3. Document prior, likelihood and conditional assumptions when using Bayesian updates.
4. Do not multiply evidence as independent when observations share a source or derive from the same underlying signal.
5. Preserve contradictory evidence.
6. Use inconclusive when a probe cannot separate causes.
7. Use unknown/out-of-distribution when no applicable rule exists.
8. Calibrate probabilities on held-out labelled cases and report by domain.
9. Never label an uncalibrated heuristic as a probability.

A diagnosis threshold must reflect measured false-repair and false-escalation costs. Do not tune thresholds solely to maximize the “resolved” count.

## 5. Safe execution

All operations must be registered capabilities. Never accept arbitrary commands from users, knowledge records or planner output.

Each capability declares OS/device/version support, permissions, read/write class, target scope, input/output schema, executable and argument construction, timeout, resource limit, side effects, data sensitivity, error taxonomy and verification.

Default to read-only. For any mutation require:
- Preview of exact action, target and normalized parameters.
- Preconditions and current-state snapshot.
- Risk, reversibility and required privilege.
- Expected effects and possible side effects.
- Backup and rollback plan.
- Explicit approval bound to this exact action.
- Audit event.
- Postcondition verifier.

High-impact/destructive operations remain blocked from autonomous execution. Never format, flash, factory-reset, repartition, write firmware, delete user data or weaken security controls. Treat logs, packet captures and diagnostics as sensitive; minimize and redact collection.

## 6. Repair verification protocol

A repair can enter verified only when:

1. The original symptom and target scope were recorded.
2. A baseline observation exists, or its absence is explicitly justified.
3. A versioned, applicable, sourced procedure was selected.
4. Preconditions and exact-action approval were recorded.
5. Execution result and errors were recorded.
6. A separate post-action test was run.
7. The postcondition tests the original symptom, not merely command success.
8. The result meets a sourced threshold or the user confirms recovery (the latter remains user_confirmed).
9. Intermittent faults get a suitable repeat/stability check or remain provisional.
10. The final result distinguishes machine-verified, user-confirmed, partially improved, not verified, failed, rolled back, blocked and escalated.

Final states:
- verified: all required postconditions passed.
- user_confirmed: user reports symptom gone; no machine verification claimed.
- improved_unverified: some evidence improved; original symptom not fully retested.
- unresolved: symptom remains or postcondition failed.
- not_verified: no valid verification path existed.
- blocked: privilege, policy, safety or capability prevented the action.
- escalated: vendor, technician or specialist is required.

Never use “resolved” as a synonym for recommended, command exited zero, KB matched or instructions displayed.

## 7. User-facing diagnostic report contract

Every report should state:

1. Problem understood: device, scope, chronology and relevant unknowns.
2. What was checked: every observation, status, time and scope.
3. What was not checked: unsupported, denied, unavailable and user-guided items.
4. Current hypotheses: supporting and contradictory evidence, alternatives and uncertainty.
5. Conclusion: diagnosed, likely, inconclusive, unknown or escalated.
6. Recommended next step: procedure, source, preconditions, risk and effort.
7. Action status: not attempted, awaiting approval, executed, blocked or failed.
8. Verification: exact test, before/after values, pass/fail and stability.
9. Sources: claim-level readable references.
10. Privacy: what artifacts were collected and where they are stored.

Never bury a safety warning or failed verification underneath a confident headline.

## 8. Durable event history

Persist events such as:
- case_created;
- observation_collected / observation_rejected;
- hypothesis_created / hypothesis_updated;
- plan_created / plan_changed;
- action_proposed / action_approved / action_denied;
- action_started / action_completed / action_failed;
- verification_started / verification_completed / verification_failed;
- case_concluded.

Each event includes case ID, monotonic sequence, UTC timestamp, schema version and producer version. Use transactions to prevent partial writes from creating misleading states. Keep sensitive raw artifacts separately with controlled retention.

## 9. Required evidence tests

For every adapter/domain, prove:
- Placeholder text never counts as an observation.
- Empty output and zero exit code do not imply health.
- Permission denial and missing binaries remain unknown.
- Unsupported platform is not healthy.
- Malformed output is rejected.
- Stale cache is identified and freshness enforced.
- Irrelevant/failed probes cannot increase hypothesis support.
- Contradictory evidence remains visible.
- Correlated evidence is not double-counted.
- Missing source mappings block factual claims or mark them unsupported.
- Recommendation cannot transition directly to verified.
- Unapproved mutation cannot execute.
- Successful command with failed postcondition is unresolved.
- User confirmation is not machine-verified.
- Crash/restart preserves action and verification history.

## 10. Measurement standard

Every accuracy, confidence, success, traceability, latency or resource metric must disclose:
- Dataset origin, license/permission and real/simulated status.
- Number of independent devices and cases.
- Train/tune/test separation if applicable.
- Device models, OS and version coverage.
- Ground-truth method and independent reviewer.
- Numerator, denominator and excluded cases.
- Uncertainty interval/distribution and error costs.
- Raw artifacts and code revision.

A perfect traceability score on synthetic cases is not proof of diagnostic accuracy. A high “resolved” percentage is harmful if achieved through false positives.
