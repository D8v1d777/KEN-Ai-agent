# KEN — P0/P1/P2 Engineering Remediation Roadmap

This roadmap turns the master-branch audit into reviewable engineering work. It is not a claim that any item is implemented. Do not expand feature breadth until the P0 truth and safety contracts pass.

## Release position

The current codebase must be treated as an experimental prototype. Do not release or market it as an autonomous repair agent until P0 gates pass. KEN remains a from-scratch, offline-oriented technical diagnostic agent; a quantized LLM is not required.

## P0 — Make diagnosis truthful and safe

### P0.1 — Introduce typed observations

Likely areas: skills/t3_execution.py, core/agent.py, core/auto_agent.py.

- Replace free-form probe semantics with the typed observation contract in docs/EVIDENCE_AND_VERIFICATION_STANDARD.md.
- Separate process invocation from observation status and diagnostic meaning.
- Return observed, user_action_required, unsupported, denied, timed_out, empty, stale, parse_error or simulated explicitly.
- Remove successful placeholder responses for Wi-Fi, battery, LED, manual ping and regional visual checks.
- A user-guided check must wait for a user observation or remain not-tested.
- Attach scope, platform, timestamp, source/procedure IDs, limitations and raw-artifact metadata.
- Use typed allowlisted adapters, safe argument arrays, timeouts and strict parsing.

Acceptance: every probe has tests for each declared OS. Placeholder, empty, unsupported and permission-denied paths cannot update live hypotheses or produce a healthy verdict.

### P0.2 — Correct evidence reasoning

Likely areas: skills/t4_reflection.py, skills/t1_symptom.py, skills/t2_planning.py, core/agent.py.

- Remove the rule that treats any successful non-empty output as support for every open hypothesis.
- Define probe-to-hypothesis outcomes: supports, contradicts, inconclusive or not_applicable.
- Fix hypothesis state handling so a leading hypothesis remains eligible for later evidence evaluation.
- Prevent backtracking from treating the same observation as new evidence.
- Prevent generic keyword overlap from creating causal confidence.
- Keep dependent evidence visible and avoid double-counting it.
- Replace arbitrary confidence deltas with sourced likelihoods or clearly labelled ordinal reasoning.
- Preserve unknown/out-of-distribution cases instead of forcing a domain.

Acceptance: failed, irrelevant, placeholder, stale or instruction-only probes produce no positive update; contradictions remain visible; tests cover negation, chronology, ambiguity and multiple faults.

### P0.3 — Separate recommendation from repair completion

Likely areas: skills/t5_resolution.py, core/agent.py, core/auto_agent.py, interface/*.

- A knowledge-base hit must not mark a repair applied.
- Implement the action lifecycle and final states in the evidence standard.
- Keep operation read-only by default.
- Require exact-action consent for every mutation.
- Add a distinct postcondition verifier for each advertised repair class.
- Separate user-confirmed from machine-verified recovery.
- Escalate electrical hazards, swollen batteries, smoke/burning, liquid ingress, failing storage with irreplaceable data and other unsafe conditions.

Acceptance: recommendation alone cannot produce verified. Command success with a failing postcondition is unresolved. Missing verifier yields not_verified.

### P0.4 — Make provenance claim-level

Likely areas: knowledge/kb.py, skills/t6_recall.py, skills/t5_resolution.py, TRAINING_SOURCES.md or a new source registry.

- Record exact source URL, publisher, title, revision, retrieval date and applicability.
- Link each rule, fact and repair step to the exact source claim.
- Reject unknown source IDs and irrelevant mappings.
- Replace “successful retrievals / recall attempts” with claim-level coverage.
- Report numerator, denominator, missing claims and invalid/outdated sources.
- A zero denominator is not_measured, not 100%.
- Store source revision/hash with the rule version.

Acceptance: a response with one unrelated source fails. Every factual repair statement maps to a reviewed source that supports that specific statement.

### P0.5 — Add independent test oracles

Likely areas: tests/, tools/golden_set.py, tools/simulator.py, tools/hard_task_sim.py.

- Keep synthetic cases for code-path coverage, labelled simulated.
- Add real-device cases collected with consent and independent ground truth.
- Keep expected outcomes outside the code/rules being evaluated.
- Assert false positives, false negatives, unsafe actions and verification failures.
- Do not accept “source present”, “fix string exists” or “no exception” as sufficient.
- Add fault injection for timeouts, permission denial, malformed logs, stale cache, KB miss, source mismatch, partial writes and crash/restart.

Acceptance: every run reports pass/fail/blocked/skipped per case, with build revision, platform and raw evidence. Simulations do not contribute to real-world accuracy.

## P1 — Build the diagnostic foundation

### P1.1 — Causal knowledge model

- Define component, fault, symptom, observation, diagnostic-test, procedure and postcondition schemas.
- Add causal edges only from inspected technical sources or independently reviewed technician cases.
- Record applicability, preconditions, exclusions, evidence rules, risk and stop conditions.
- Include negative/disconfirming evidence.
- Version the knowledge and support review/rollback.
- Start with Windows/Linux host diagnostics and home networking before claiming all consumer devices.

Acceptance: every high-value rule has a source, discriminating observation, counterexample/negative test and independent verification procedure.

### P1.2 — Diagnostic planner

- Rank checks by expected information gain, risk, cost, user effort and time.
- Ask the most discriminating safe question when telemetry is unavailable.
- Record which observations each test can actually produce.
- Stop when no safe informative action remains.
- Bound checks, timeouts and repeats.

Acceptance: a reviewer can explain why the chosen check is safer and more informative than the alternatives.

### P1.3 — Platform adapters

Build and test separately:
- Windows: native PowerShell/CIM and documented Windows diagnostics.
- Linux: NetworkManager, systemd/journal, iproute2 and documented kernel/system interfaces.
- Android: companion/service with explicit Android permissions.
- Networking/IoT/TV/printer/console: documented local/vendor interfaces where available; otherwise guided observation.

Acceptance: publish a support matrix. Unsupported returns unsupported, never healthy.

### P1.4 — Durable state and privacy

- Replace mutable Markdown runtime state with a transactional structured store.
- Keep Markdown/JSON as human-readable exports only.
- Add schema migrations, restart recovery and backup tests.
- Preserve ordered observations, exact approvals, action events and verification.
- Define data minimization, redaction, retention, export and deletion.
- Separate per-case state from global kill-switch/policy state.

Acceptance: crash/restart and concurrent access tests preserve complete cases without loss, duplication or cross-case leakage.

### P1.5 — Output integrity

- Label observed, user-reported, inferred and source-derived statements separately.
- State what could not be inspected and why.
- Explain competing hypotheses and what would distinguish them.
- Give applicable sourced procedures.
- Never call something fixed without a valid state transition and verifier.

Acceptance: response contract tests reject fabricated certainty and incorrect lifecycle labels.

## P2 — Expand only after P0/P1

- Add domains using the same evidence contract.
- Complete offline voice only with real recording, STT/TTS engines, model files, licensing, language coverage and measured lifecycle/resource use.
- Complete translations for all user-facing diagnostic and safety content.
- Add privacy-controlled log import.
- Add opt-in feedback and reviewed knowledge curation.
- Add a local UI after diagnostic state and output contracts stabilize.

## Suggested implementation sequence

1. Add typed observation, evidence, action and verdict contracts plus tests.
2. Convert T3 probes and remove placeholder-success behavior.
3. Correct T4 evidence updates and loop semantics.
4. Correct T5 lifecycle and verification behavior.
5. Add source registry and claim-level provenance enforcement.
6. Add independent challenge tests and a real-device collection protocol.
7. Replace MEMORY.md runtime writes with a database and migrations.
8. Implement Windows/Linux adapters for the first supported domains.
9. Build the causal knowledge model and risk-aware planner.
10. Expand domains, voice, languages and UI.

Do not perform this as a giant rewrite. Each step should be a small reviewable change with a failing test first, explicit acceptance criteria and regression evidence.

## Release checklist

- [ ] No simulated/placeholder value can enter live observations.
- [ ] Generic probe success cannot increase confidence.
- [ ] No fix recommendation can be labelled verified.
- [ ] Unsupported platform cannot be labelled healthy.
- [ ] No unsourced factual claim is labelled verified.
- [ ] Mutations are exactly approved and audited.
- [ ] Every advertised repair class has a postcondition verifier.
- [ ] Case history survives restart and safety state survives session reset.
- [ ] P0 challenge cases pass or are correctly blocked/escalated.
- [ ] False-positive and false-negative rates are measured on held-out cases.
- [ ] Performance/resources are measured on named hardware.
- [ ] User-facing capability claims match the tested support matrix.
