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
- UTC collection time plus monotonic event ordering;
- target identity and exact scope;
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


## 11. Approval token and execution-time authorization

A user approval is not a generic boolean. It is a narrowly scoped authorization record bound to:
- case_id and action_id;
- capability ID and adapter version;
- canonical target identity and normalized parameters;
- a deterministic digest of the exact action preview;
- the risk and rollback summary the user saw;
- approver identity/context and approval timestamp;
- expiry time and unique one-use nonce;
- policy version and precondition snapshot.

The execution layer must recompute the digest and revalidate target scope, current state, policy, preconditions and expiry immediately before mutation. Any changed parameter, target, binary, adapter version or precondition invalidates the approval. Mark the nonce consumed transactionally before dispatch to prevent replay after a crash; reconcile uncertain execution state before allowing a retry.

A UI confirmation, CLI yes/no response, stored preference or approval of a previous action is not sufficient for a different action. A failed or expired approval must not be silently renewed.

## 12. Observation quality, freshness and clock integrity

Track at least:
- origin: adapter, user, imported artifact, external reference or simulator;
- integrity: validated, partially validated, malformed or untrusted;
- freshness: captured time, maximum allowed age and stale status;
- scope match: exact, partial or unknown;
- completeness: complete, partial or empty;
- repeatability and known measurement error;
- collection privileges and permission limitations.

Use UTC wall-clock timestamps for human-readable chronology and a monotonic clock for ordering/durations within one process. Wall clocks can be wrong or adjusted; do not use them alone to infer event order. Record clock uncertainty where material.

A cached observation is not automatically invalid, but it must be labelled cached and accepted only under a documented freshness policy for that specific diagnostic. Do not reuse a previous user's or device's observation without an explicit identity and scope match.

## 13. Privacy and artifact handling

Diagnostic output can expose usernames, email addresses, hostnames, IP/MAC addresses, SSIDs/BSSIDs, serial numbers, file paths, installed software, process arguments, account state and security posture.

- Collect only fields needed for the current diagnostic question.
- Redact secrets before they enter logs or persistent storage, not merely when displayed.
- Do not collect full packet payloads, browser history, private files or environment variables by default.
- Keep raw artifacts local and short-lived unless the user explicitly opts into retention.
- Restrict artifact directories and avoid following symlinks outside the approved root.
- Apply size limits, safe archive extraction and parser timeouts.
- Provide clear user export/deletion controls and document retention.
- A hash is an integrity aid, not encryption or access control.
- Test redaction with synthetic canary secrets across success, exception and crash paths.

## 14. Benchmark design and ground-truth integrity

The public challenge catalogue is a prompt/discriminator catalogue, not a gold-labelled dataset. It must not contain assumed correct answers or serve as the only evaluation split.

For a scored benchmark:
- Maintain a separate, access-controlled oracle with ground-truth cause, evidence basis, allowed conclusions, unacceptable actions and expected verification. Do not include the oracle in prompts or production KB.
- Use a development set for rule authoring, a validation set for tuning, and a held-out test set for final evaluation. Split by physical device/site or independent incident, not merely by paraphrased prompt, to prevent leakage.
- Deduplicate near-identical incidents and record provenance/consent/license.
- Have an independent technician/adjudicator label outcomes; resolve disagreement or keep the case unresolved.
- Treat root cause labels as confirmed, probable, multiple, unknown or indeterminate. Do not force a single root cause.
- Report abstention coverage and selective risk alongside diagnostic metrics.
- Publish per-domain precision/recall, false-positive rate, false-negative rate and uncertainty intervals where sample sizes permit.
- Record benchmark version and code/knowledge commit so results are reproducible.
- Never promote benchmark cases into active KB knowledge solely because KEN answered them correctly.

Synthetic fault injection is valuable only in isolated VMs, lab devices or disposable test environments. Never create a dangerous real electrical, battery, thermal, storage or network condition merely to obtain a test case.

## 15. Verification strength and intermittent conditions

Classify verification:
- V1 — Direct machine measurement of the original failure condition after action.
- V2 — Independent machine test of the relevant postcondition, but not the exact original symptom.
- V3 — User-confirmed outcome with explicit wording and timestamp.
- V4 — Partial improvement or proxy metric only.
- V0 — No valid verification performed.

Only V1 can normally support a machine-verified recovery claim. V2 must be reported as indirect verification with its limitation. V3 is user_confirmed, V4 is improved_unverified and V0 is not_verified. A domain-specific standard may impose stricter requirements.

For intermittent faults, define a recurrence/stability window before the action and verification. One clean check immediately after a restart is not sufficient when the symptom historically recurs after hours or under load.

## 16. Required negative and adversarial tests

In addition to the tests already listed, include:
- Approval replay, expired approval and parameter substitution.
- Target-scope expansion and DNS/IP rebinding where network probes resolve names.
- Symlink/path traversal and archive extraction traversal.
- Oversized, deeply nested and malformed logs/archives.
- Secret leakage in exceptions, crash reports and debug logs.
- Correlated observations and duplicate artifacts.
- Clock rollback, timezone changes and stale timestamps.
- Two simultaneous cases/users with crossed event IDs.
- Process crash between approval consumption, action dispatch and result persistence.
- Read-only replay proving no adapter or action can run.
- Malicious text in KB/source/logs attempting to alter policy or issue commands.


## 17. Typed event and case schema requirements

Implement schemas with explicit types and versioning. The following field meanings are mandatory even if the storage representation differs:

- Identifiers: opaque UUID/ULID or equivalent, not user-controlled filenames.
- Timestamps: UTC wall-clock time plus monotonic sequence/elapsed metadata.
- Enumerations: validate against a closed set; reject unknown states rather than silently coerce them.
- Measurements: numeric value, unit, scale, valid range, method and quality; never store a bare number without a unit where units apply.
- Device scope: device/OS/model/revision and exact target; unknown fields remain null/unknown.
- Provenance: origin, adapter/parser version, source or artifact reference and collection context.
- Schema version: every persisted event and import includes a version; migrations are explicit and reversible where possible.

Do not deserialize untrusted Python objects, execute document macros, resolve arbitrary links embedded in logs, or trust file extensions. Parse imports as data in a restricted process with file-size, nesting, time and memory limits.

## 18. Observation collection and freshness policy

An observation may be technically valid but not useful to the current diagnosis. Evaluate:
- identity match: does this result belong to the target device/case?
- scope match: does it cover the failing app/interface/network path?
- time relevance: is it recent enough for the current claim?
- measurement validity: is the value within the parser's expected domain?
- method limitations: does this probe support the conclusion being drawn?
- independence: is it derived from another observation already counted?

When DNS is checked through a resolver cache, for example, do not describe it as an authoritative answer unless the test actually queried the authoritative server. When ICMP fails, do not infer the host is offline; ICMP may be filtered. When an application-level check succeeds, do not infer every application protocol works.

A negative result means only that the specific test did not observe the tested condition within its scope and time window. It does not prove the condition is impossible.

## 19. Action safety invariants

The policy engine must be separate from the planner and executor. The planner may recommend a capability; it cannot grant permission.

For every action:
1. Resolve the requested action to a registered capability and schema.
2. Validate target ownership/authorization and scope.
3. Validate current state and preconditions.
4. Generate a human-readable preview and canonical action digest.
5. Obtain a one-time approval tied to that digest and an expiry.
6. Revalidate all conditions immediately before dispatch.
7. Record execution start/result and reconcile uncertain outcomes after crashes.
8. Run the declared verifier.
9. Record the final outcome without upgrading user confirmation to machine verification.

If the process crashes after dispatch but before recording the result, mark execution state as uncertain and reconcile from the device/audit trail. Never blindly retry a potentially non-idempotent action.

## 20. Reporting and alert severity

Separate:
- diagnostic confidence/support;
- severity of potential impact;
- urgency/time sensitivity;
- safety risk;
- certainty that the observed condition exists.

A low-confidence hypothesis may still have high safety urgency (for example, a suspected swollen battery). Conversely, a high-confidence cosmetic issue may have low urgency. Do not collapse these into one score or use confidence to decide whether a hazard warning is shown.

A report should distinguish a current verified hazard from a user-reported hazard and should give a conservative stop instruction when the potential consequence is serious.

## 21. Measurement and statistical reporting

For held-out evaluation, report sample counts and uncertainty. Use exact binomial intervals or a clearly specified alternative for proportion metrics when sample sizes are modest. Avoid precision that the sample cannot support.

For probability calibration:
- Brier score and log loss require probability forecasts with known outcomes.
- Reliability diagrams must show bin counts and the binning policy.
- Expected calibration error is sensitive to bin choice and sample size; never present it alone.
- Report calibration by domain and, where feasible, device family and fault class.
- Compare against simple baselines such as always-abstain, majority class and a transparent rule baseline.
- Use paired comparisons when evaluating two KEN versions on the same independent cases.

Do not use benchmark scores as a substitute for safety review or field monitoring.
