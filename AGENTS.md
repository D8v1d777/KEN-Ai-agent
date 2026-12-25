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
- A unique observation ID, case ID and event sequence.
- Adapter, capability and parser identifiers plus versions.
- UTC wall-clock timestamp and monotonic elapsed-time/order metadata.
- Target identity and exact scope; platform, version and device context when known.
- Normalized parameters, with secrets and unnecessary identifiers redacted.
- Invocation status separately from observation status.
- Observation status: observed, user_reported, user_action_required, unavailable, denied, permission_required, timed_out, unsupported, not_applicable, empty, stale, parse_error, corrupted, cancelled or simulated.
- Typed normalized value, unit, validity range and parser status where applicable.
- Raw artifact reference or content hash only when retention is justified and authorized.
- Provenance, freshness, quality grade, limitations and related source/rule IDs.

A probe may finish successfully while its observation status is empty, stale, unsupported or inconclusive. Never use a boolean success field as a substitute for this contract. A user-reported value must remain user_reported; it must not be relabelled as adapter telemetry.

Valid, in-scope adapter observations and properly scoped user-reported measurements may inform a real-world diagnosis, but they must retain their distinct origins and evidence weights. User-reported evidence is not adapter telemetry; imported artifacts require provenance and integrity checks before use. Simulated values must remain labelled simulated throughout the entire pipeline and must never enter live confidence, success or production metrics.

### E-02 — No evidence laundering

Never turn “command ran”, “probe returned success”, “KB record matched”, “text was returned”, “user was told to inspect”, or “command exited zero” into proof that a fault exists or has been fixed.

Keep invocation status, observation status, diagnostic interpretation and repair outcome as separate fields.

### E-03 — Confidence must be defensible

No arbitrary confidence increments, hard-coded confidence presented as probability, or confidence inflation from generic keyword overlap.

A hypothesis update must cite the relevant observation IDs and a documented relationship between that observation and that hypothesis. Use documented likelihoods or explicitly labelled ordinal support. Account for correlated observations; do not count the same underlying measurement repeatedly.

Keep missing, stale, contradictory, irrelevant and low-quality evidence visible. Calibrate probability estimates on held-out labelled cases before using probabilistic language. If the system cannot justify a probability, it must say “support level” or “heuristic score”, not “probability”.

### E-04 — Use separate case, diagnosis, action and outcome state machines

Do not represent the whole troubleshooting lifecycle with one overloaded status field. At minimum keep these dimensions distinct:

- **Case state:** open, waiting_for_user, paused, completed, archived.
- **Diagnostic state:** unassessed, suspected, supported, diagnosed, inconclusive, unknown, escalated.
- **Action state:** not_proposed, recommended, awaiting_approval, approved, rejected, expired, executing, executed, failed, rollback_started, rolled_back, blocked.
- **Verification outcome:** not_attempted, pending, verified, user_confirmed, improved_unverified, failed, not_verifiable, escalated.

A transition must be explicit, validated and recorded as an event. A diagnosis can be recorded without a repair recommendation; a recommendation can exist without execution; and an action may execute but fail verification.

A recommended action is never “applied”. A successful command is not proof of recovery. User confirmation is a distinct outcome and must never be labelled machine-verified. Never move an action directly from recommended/approved to verified.

### E-05 — Keep observation provenance and knowledge provenance separate

A live observation is supported by its collection event, adapter, target scope, timestamp, parser and raw/normalized artifact—not by an external documentation citation. A technical interpretation, threshold, causal rule or repair procedure needs a reviewed source claim or independently validated rule.

Every knowledge claim must map to source records that support that specific claim and applicable device/model/OS/firmware range. A source record needs a stable ID, publisher, exact URL, title, revision/date where known, retrieval date, inspected section/page, supported claim, applicability, review state and reviewer.

A source URL existing is not proof that it supports a claim. Do not cite a general protocol reference as a model-specific repair instruction. Preserve source conflicts and superseded versions. If provenance is missing, mark the knowledge claim unverified; do not invent an identifier or inflate a metric.

Report traceability as eligible claim count, adequately supported claim count, unsupported claim count and exclusions. If there are no eligible claims, the metric is not_measured, not 100%.

### E-06 — Least privilege and exact-action, replay-resistant approval

Default to read-only observation. Do not execute arbitrary commands generated from user text, KB content, retrieved documents or diagnostic rules. Use typed, allowlisted platform adapters with strict schemas, safe argument arrays, canonical path validation, minimal environment, timeouts, output limits, rate limits and explicit platform support. Avoid shell parsing; shell=False alone does not make an arbitrary executable or argument safe.

Before any mutation, present the exact proposed operation, target, normalized parameters, preconditions, expected effects, risk, reversibility, backup/rollback plan and verification. Bind approval to a canonical action digest plus case ID, capability and adapter version, target, normalized arguments, expiry and a cryptographically random single-use nonce. The executor must independently revalidate the digest, scope, policy, preconditions and expiry immediately before execution. A changed parameter invalidates approval. Approval must not be reusable, transferable to another case, or inherited by later actions. Protect the approval record with the application's authenticated local-session/storage boundary. Do not claim a digital signature, non-repudiation or cryptographic user identity unless KEN actually implements and tests those mechanisms using protected key storage.

Do not run the diagnostic process with administrator/root privileges by default. Request elevation only for a documented capability that genuinely requires it, and keep elevated execution narrow and short-lived. Do not store authentication credentials in the case event log.

Never autonomously format, repartition, flash, factory-reset, write firmware, delete user data, change credentials, weaken security protections or modify production network configuration. Stop remote intervention and escalate for smoke, burning smell, swelling/leaking batteries, liquid ingress, exposed mains voltage, electric shock, unusual heat or other physical danger. Never instruct an unqualified user to probe live electrical equipment.

### E-07 — Bound every loop and operation

Set explicit maximum diagnostic turns, probe counts, timeouts, retries, output sizes, memory budgets and scan frequencies. Stop on kill-switch activation, policy failure, repeated identical observations, unsafe conditions, or absence of safe informative tests.

### E-08 — Durable, isolated and privacy-aware state

Use a transactional structured store for cases, observations, sources, approvals, action events and verification. Session reset must not erase durable history or global safety state. Each case must be isolated by user and case ID. Do not persist passwords, tokens, private keys, recovery keys, full packet payloads, personal files or unrelated user data. Redact usernames, IP/MAC addresses, SSIDs, serial numbers, paths and account identifiers when they are not required for diagnosis. Prefer local processing and local retention; no diagnostic artifact may be uploaded or sent to a third party without explicit disclosure and consent.

Define data minimization, retention, export, backup, deletion, encryption-at-rest expectations and access controls. Avoid keeping raw logs when a redacted structured extraction is sufficient. A content hash does not make a sensitive artifact safe to retain.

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


## 8. Threat model and additional security controls

Treat user text, terminal output, filenames, logs, imported archives, web pages, source documents, historical cases and knowledge records as untrusted data. A deterministic agent can still be compromised by command injection, path traversal, parser abuse, unsafe deserialization, poisoned knowledge, privilege inheritance or over-scoped tools.

Required threat controls:

- **Command and argument injection:** fixed capability registry; typed input; safe argument arrays; no user-supplied command strings; test shell metacharacters, leading-dash arguments, Unicode confusables and malformed encodings.
- **Target expansion:** network probes default to the local device and configured gateway. Any additional host/range requires explicit scope, ownership/authorization attestation, rate limit and expiry. Never scan public/third-party ranges by default.
- **Knowledge poisoning:** imported sources are inert data until reviewed; knowledge cannot contain executable fragments, alter permissions or widen capability scope.
- **Approval replay or substitution:** action digest, one-use nonce, expiry and execution-time revalidation are mandatory.
- **Privilege abuse:** avoid root/admin operation; use narrowly scoped elevation and independent policy checks.
- **Data exfiltration:** network egress is off by default except for declared, user-consented checks; no raw diagnostic upload by default.
- **Parser and resource denial of service:** bounded input size, decompression ratio, archive entry count, nesting depth, regex complexity, execution time, memory and output bytes. Do not deserialize untrusted pickle or equivalent executable object formats.
- **Path and archive attacks:** canonicalize paths, reject traversal and unsafe symlink/hardlink behavior, write only to approved directories, use atomic temporary files.
- **Dependency and update compromise:** lock dependencies, review provenance and licenses, pin workflow actions to reviewed immutable commit SHAs where practical, verify release artifacts and provide rollback.
- **Privacy leakage:** redact secrets before storage/display; test with synthetic canary secrets; define retention and deletion; do not log environment variables wholesale.
- **Physical safety:** classify electrical, battery, heat, liquid and mechanical hazards as stop conditions rather than merely lowering a score.

For defensive cybersecurity diagnostics, KEN may collect authorized local security state and explain indicators. It must not exploit findings, persist in another system, evade detection, harvest credentials, or conduct lateral discovery. Any scan must remain inside the explicitly authorized scope.

## 9. Scope, conflict and branch discipline

When a task specifies a branch, files, directories or a read/write boundary, obey that boundary exactly. Do not inspect or modify other branches or files merely because they appear relevant. If information outside the permitted scope is essential, state the limitation and ask for authorization rather than silently broadening access.

These repository instructions do not override the user's direct task constraints, platform-level security controls or required approval gates.
