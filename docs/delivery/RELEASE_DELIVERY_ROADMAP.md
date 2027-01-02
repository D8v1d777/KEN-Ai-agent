# KEN — Release Delivery Roadmap

**Document status:** Delivery specification; implementation and release readiness are not established by this document.  
**Release target:** A narrowly scoped `v0.1.0` pilot build, followed—only after pilot exit criteria—by a separately qualified `v1.0.0` public release. Version numbers are proposals, not commitments; do not tag or publish either version until its gate passes.  
**Canonical role:** This is the release-delivery roadmap. `docs/REMEDIATION_ROADMAP.md` remains the technical remediation reference and must be read alongside this file.

---

## 1. Executive release decision

**Current decision: NOT RELEASE READY.**

This is not a judgement that all local work is defective. It is the only defensible release status based on the evidence available from the connected remote repository: `main` is a specification/documentation branch and did not expose the reported local runtime/test tree at the inspected starting commit. The local engineering state must be freshly inspected by Claude Code before any feature is called implemented or any release is declared.

The release target is deliberately narrower than “KEN can diagnose every computer, every phone and every wireless device.” The first release should deliver a reliable core on explicitly qualified platforms and domains, with clear unsupported states, useful alternatives and complete evidence trails.

### Proposed first-release product boundary

KEN v0.1.0 should aim to provide:

- A local-first, inspectable technical diagnostic workflow.
- A narrow, verified Windows and Linux support matrix, based on adapters actually implemented and tested in the local codebase.
- A sourced knowledge base with claim-level provenance and applicability.
- Typed observations that distinguish live, user-reported, inferred, simulated, stale, denied and unavailable evidence.
- Bounded diagnostic planning with explicit fallbacks and safe abstention.
- Durable case history and truthful recovery/verification states.
- A friendly, accessible UI that presents diagnosis as a guided conversation with scannable evidence cards.
- An opt-in simulation challenge lab that can run without paid accounts, while keeping all simulation evidence separate from production observations.
- Read-only local network/device visibility only where the exact mechanism and target scope are authorized and supported.

Do **not** advertise autonomous repair, universal device compatibility, unrestricted Bluetooth/Wi-Fi/NFC access, production-grade RSI learning, calibrated diagnosis probabilities, offline voice, or measured accuracy until the relevant gates pass.

### Release levels

| Level | Meaning | Gate |
|---|---|---|
| R0 — Repository baseline | Exact local source, branch, dependencies, commands and existing user changes known | Reproducible baseline |
| R1 — Trustworthy core | No evidence laundering, false healthy states or false repair completion | All P0 truth/safety gates pass |
| R2 — Useful diagnostic slice | At least one useful domain on each explicitly supported OS | Independent challenge cases pass |
| R3 — Measured reasoning | Hypothesis scoring and next-test choice are explainable and calibrated where probabilities are used | Held-out evaluation with uncertainty |
| R4 — Platform and product hardening | Adapter-by-adapter qualification, persistence, recovery, UI, packaging, privacy and documentation agree | Release-candidate test matrix passes |
| R5 — Pilot | Real users can run the declared feature set safely with support/feedback route | Pilot exit criteria pass |
| R6 — Public release | Signed/versioned artifact, support statement, release notes and rollback path | All release gates pass; maintainer authorizes publication |

R5 is the controlled pilot gate; R6 is the public-release gate. A pilot is not a public release. Do not mark either stage complete merely because code compiles or CI is green.

---

## 2. Evidence contract for every task

Every roadmap task must include all of these fields in its issue, plan or completion report:

1. **Task ID and user outcome.**
2. **Task status:** `NOT_STARTED`, `IN_PROGRESS`, `BLOCKED`, `IMPLEMENTED_UNVERIFIED`, `VERIFIED`, `DEFERRED`, or `NOT_APPLICABLE`. These statuses are defined in `DELIVERY_EXECUTION_PROTOCOL.md`. Use separate finding classifications (`CONFIRMED`, `NOT_REPRODUCED`, `ALREADY_FIXED_ON_TARGET`, `OBSOLETE`, `INSUFFICIENT_EVIDENCE`) when auditing suspected defects.
3. **Proof basis**, using one or more:
   - `REPOSITORY`: exact path, symbol, commit/HEAD and observed behavior.
   - `TEST`: exact test name, command, output, environment and result.
   - `STANDARD`: primary standard/vendor/OS document and exact supported claim.
   - `RESEARCH`: paper/book/report and the method or finding it supports.
   - `DERIVATION`: displayed mathematical definition/derivation and numerical tests.
   - `USER_REQUIREMENT`: explicit product decision, not a technical proof.
   - `NO_EVIDENCE`: the task remains a hypothesis and may not be represented as implemented.
4. **Exact files/functions** expected to change, first revalidated against the local tree.
5. **Positive, negative, failure, permission, timeout and recovery tests** appropriate to the behavior.
6. **Acceptance criteria** that can be mechanically or independently checked.
7. **Primary route and fallback route.**
8. **Safety/privacy/resource impacts.**
9. **Dependencies and sequencing constraints.**
10. **Primary route, safe fallback and stop condition.**
11. **Evidence artifact** (test report, source record, benchmark run ID, screenshot, trace or reproducible command).
12. **Reviewer and review result**, where independent review is required.

A source citation proves that the cited document exists and may support only the claim its inspected section actually makes; it does not prove that KEN implements the feature. A mathematical formula specifies a method under stated assumptions; it does not prove implementation, correctness or calibration. Keep task justification evidence separate from completion evidence. If no applicable external standard exists, derive the contract, state assumptions and create an independent executable test oracle. If neither a defensible source nor a valid derivation/oracle exists, record an evidence gap and do not start implementation under a fabricated rationale.

### Evidence that does not count by itself

- A roadmap row, prompt, comment, generated code or README statement.
- A test fixture, mock, replay or simulator output represented as a live observation.
- A successful subprocess exit code without a validated observation and postcondition.
- A URL existing without inspection of the exact section and applicability.
- A simulator pass presented as real-device success.
- A model/provider response or Claude/subagent self-report without independent repository and test verification.
- A large corpus word count or a benchmark score without cohort, oracle, sample size and uncertainty.

---

## 3. Release workstreams and dependency order

### Definition of Ready / Definition of Done

A task is **Ready** only after its existence is justified, its current target path is inspected, its dependencies are known, its acceptance evidence is defined and its fallback/stop condition is explicit. Do not create speculative files or tests just to make a planned task appear to exist.

A task is **Done** only when its acceptance criteria are met with fresh evidence from the target implementation checkout. The progress record must include exact branch/HEAD, files, commands, exit status, observed counts, test environment, artifact IDs and independent review where required. Documentation-only edits may verify documentation consistency, but they cannot mark runtime capabilities verified.

Never silently change an acceptance criterion after a failing test. Record a proposed change, its rationale and its effect on release risk; preserve the original criterion and result.

### Dependency rules

- DEL-001 and DEL-002 precede implementation changes.
- DEL-010 and DEL-011 are foundational contracts; DEL-013, DEL-014 and DEL-016 depend on their agreed interfaces.
- DEL-012 precedes activation of new knowledge claims; DEL-013 requires claim-level provenance.
- DEL-020 precedes claims based on the challenge benchmark; DEL-024 requires a separately governed real-device cohort.
- DEL-030 and DEL-050 precede each new wireless/device adapter. Each protocol row is independently qualified; passing one adapter does not unlock another.
- DEL-040–044 follow stabilization of observation, diagnosis, action and verification outputs.
- DEL-051–056 depend on the relevant R4 qualification gates; DEL-054 is a pilot, not a substitute for R6 release approval.

Independent research and non-overlapping read-only audits may run in parallel. Shared interface changes, migrations and release-critical integration are serialized behind an agreed contract.

### Workstream A — Baseline, contract and release scope

| ID | Delivery task | Proof / existence basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-001 | Reconcile local source checkout with this delivery pack | Local Git branch/HEAD/status; root file tree; repository contract | Existing working tree preserved; current implementation branch identified; no undocumented assumptions | Stop source edits if the reported checkout is missing; retain this packet as specification only |
| DEL-002 | Build source-to-capability inventory | Exact runtime files, public entry points, tests and current UI; compare with product claims | Every advertised capability classified implemented/tested/simulated/planned/unsupported | Narrow product scope to verified capabilities |
| DEL-003 | Freeze v0.1.0 support matrix | Vendor/OS docs plus direct adapter tests per OS and version | Each row states device/OS/version, permission, capability and limitations | Mark unsupported and offer guided/user-exported evidence |
| DEL-004 | Reconcile canonical docs | AGENTS, CLAUDE, architecture, evidence, remediation, challenge suite, source registry | No contradictory status, stale paths or claims of completion without evidence | Record a conflict note and keep stricter contract |

### Workstream B — Truthful diagnostic core (release blocker)

| ID | Delivery task | Required design or source basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-010 | Typed observation contract end-to-end | Existing `AGENTS.md` E-01/E-02; evidence standard | Every observation carries origin, target, time, status, adapter/parser version, scope, validity and provenance | Return `unavailable`, `unsupported`, `denied` or `user_action_required`; never substitute values |
| DEL-011 | Separate case, diagnosis, action and verification state machines | Existing `AGENTS.md` E-04 | Impossible transitions rejected; recommendation cannot become verified; action requires an event | Keep case open/inconclusive and present user-visible next step |
| DEL-012 | Claim-level knowledge provenance | NIST/vendor/OS sources; existing evidence standard E-05 | Every active technical claim has exact source section, applicability and review status | Mark claim unverified and do not use it for a repair recommendation |
| DEL-013 | Causal fault/rule model | Source-backed causal claims or independently reviewed cases | Active rules include applicability, disqualifiers, positive/negative evidence and test procedure | Use a guided question or abstain; do not infer causality from keyword overlap |
| DEL-014 | Safe planner with fallback path | Mathematical model in `THINKING_MODE_MATHEMATICAL_SPEC.md` | Each selected test is registered, scoped, authorized, risk-bounded and explainable | Choose next safe informative alternative; if none, ask user or escalate |
| DEL-015 | Persistence, migrations, recovery and privacy | Existing architecture direction and evidence standard | Restart/concurrency/migration tests preserve case event order and prevent leakage; export/delete works | Keep an explicit export and read-only mode until migration safety is established |
| DEL-016 | Independent postcondition verification | Existing evidence standard; per-adapter verifier contract | No result is called fixed without a fresh independent postcondition | Report `improved_unverified`, `not_verifiable` or `failed` |
| DEL-017 | Resource and loop budgets | Existing AGENTS E-07; measured target devices | Bounded turns, probes, output, wall time, RSS, caches and retries; stop reason persisted | Disable optional background/expensive capability; keep interactive bounded checks |
| DEL-018 | RSI prerequisite recovery and first qualified cycle | The four blockers are a prior reported finding, not current verified facts. Locate and inspect `RSI_PREREQUISITE_RECOVERY_AUDIT.md` in the implementation checkout. If absent, repeat the read-only source audit and record the result. | Observation-specific hypotheses, fair paired baseline/candidate evaluation, persisted result, reproducible acceptance/rejection and later-cycle reuse; all safety invariants remain intact. | Keep RSI design-only/declarative; do not execute candidate code unless genuine isolation is independently established and promotion is authorized. |

### Workstream C — Test data, simulation and research corpus

| ID | Delivery task | Proof basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-020 | Split open challenge catalogue from controlled oracle | Current benchmark suite; benchmark governance in remediation roadmap | Public cases do not leak the hidden expected labels; split by incident/device, not paraphrase | Keep public suite for exploration and use a separately curated internal oracle |
| DEL-021 | Add deterministic simulation adapters | Simulator documentation and simulator-specific executable checks | All emitted records have origin `simulated`; live confidence/metrics reject them | Use local fixtures and deterministic fault injection |
| DEL-022 | Create reproducible challenge curriculum | Simulation lab spec | Versioned case IDs, fault injection, expected outputs, seeds, simulator version and checksums | Run tests on MakeCode/Falstad or local Renode; no account-dependent dependency |
| DEL-023 | Curate source-linked knowledge in batches | Research source register and per-claim source review | Each fact/rule has claim, source revision, exact section, applicability, reviewer and test | Store as `draft`; do not activate incomplete sources |
| DEL-024 | Real-world opt-in validation protocol | Consent/privacy requirements in AGENTS and NIST baseline | Separate real-device cohort, independent ground truth, redaction and user consent | No accuracy claim; continue only simulator/contract validation |

### Workstream D — Device and wireless integrations

| ID | Delivery task | Proof basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-030 | Capability manifest and device registry | NIST device identity/interface controls | Device identity, owner authorization, protocol, version, permissions and capabilities explicit | User-supplied model/serial details or guided inspection |
| DEL-031 | Local network discovery through declared services | IETF RFC 6762/6763; device scope authorization | Only approved local link/services queried; rate-limited; no generic port sweep | Read configured router/gateway export or ask user to identify target |
| DEL-032 | Wi-Fi adapter | OS/vendor APIs and configured gateway API docs | Read-only status for a declared supported host/router; no generic “Wi-Fi can inspect all devices” claim | Ask user to export router/client diagnostics |
| DEL-033 | Bluetooth LE adapter | Bluetooth Core security architecture; Android permission documentation | User-initiated, scoped scan; pairing/bonding/authentication; allowlisted GATT reads only in first release | OS Bluetooth settings and vendor app export |
| DEL-034 | NFC adapter | NFC Forum NDEF; mobile OS reader-mode permissions | Read-only NDEF tag handling first; parser bounds; never execute tag URI/control payload automatically | Ask user to copy the displayed tag payload or skip |
| DEL-035 | Matter controller integration | CSA Matter commissioning/discovery spec | Commissioned/fabric-authorized device only; explicit controller, protocol version and device type | Manufacturer hub/app status export |
| DEL-036 | Zigbee/Thread/IR/RF and vendor-specific adapters | Respective protocol specs plus required coordinator/transceiver | Per-radio hardware support, explicit target consent and versioned adapter | Mark unsupported; use approved gateway or guided inspection |
| DEL-037 | Device command safety and audit | NIST logical access/data protection; exact-action approval contract | Read-only default; exact action digest/target/expiry/nonce and execution-time revalidation for any permitted mutation | Keep control disabled and provide vendor workflow instructions |

### Workstream E — User interface and product experience

| ID | Delivery task | Proof basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-040 | Lock the conversation-first information architecture | Google Assistant conversation design references | User can understand prompt, result, evidence, next step and stop state without reading raw logs | Text-only accessible flow |
| DEL-041 | Doodly visual system | UI brief plus design tokens and visual QA | Distinct brand character; restrained doodle accents; no loss of readability or state clarity | Use neutral cards and simple line icons |
| DEL-042 | Evidence/result cards and next-step chips | Google visual component guidance | Every card has source/status text and meaningful accessible labels; options can be declined | Simple headings and button/list controls |
| DEL-043 | Accessibility and responsive behavior | WCAG 2.2 AA baseline | Contrast, focus, keyboard, screen reader, zoom/reflow, motion preferences and target-size checks pass | Remove motion/decorative effects and preserve semantic controls |
| DEL-044 | User trust, consent and engagement | NIST privacy/access controls; user-centered design | No manipulative streaks, guilt, forced engagement or infinite loop; clear session stop/pause controls | Plain professional mode always available |

### Workstream F — Packaging, security, pilot and release

| ID | Delivery task | Proof basis | Acceptance gate | Fallback |
|---|---|---|---|---|
| DEL-050 | Threat model and security review | Existing AGENTS threat model; NIST/OWASP source register | Scope, trust boundaries, secrets, local network, parser and authorization tests reviewed | Disable affected adapter; release core only if threat is isolated |
| DEL-051 | Installation and upgrade path | Supported OS package/build process | Fresh install, upgrade, repair/uninstall, permissions and rollback tested on named OS | Ship portable/manual install only with explicit limitations |
| DEL-052 | Privacy and data controls | Existing evidence standard; applicable law/policy review | Local storage, redaction, retention, export, deletion and network disclosure verified | Disable optional collection/cloud transfer |
| DEL-053 | Full regression and adversarial qualification | Release test matrix and independent reviewer | Complete reproducible run, zero unresolved release-blocking defects | Delay release; keep pilot restricted |
| DEL-054 | Pilot with real users | Opt-in study protocol and incident handling | Users complete tasks; safety incidents, task failure, confusion and support demand reviewed | Return to internal alpha; narrow supported scenarios |
| DEL-055 | Public release artifact and release notes | Build provenance, versioning, checksums/signatures and rollback | Installable artifact is reproducible or provenance-backed; declared compatibility exact | Do not publish; distribute only internal test artifacts |
| DEL-056 | Post-release maintenance policy | Versioned sources, vulnerabilities, issue handling and support scope | Owner, update cadence, security contact, deprecation and data deletion documented | Keep release marked experimental and unsupported |

---

## 4. Release sequence and unlock rules

The order is dependency-driven, not a flat feature wish list.

1. **R0 baseline** unlocks implementation changes only after the actual local checkout and its working-tree state are verified. Without that checkout, perform documentation/source research only.
2. **R1 truth/safety** unlocks diagnostic feature breadth; do not add more device types before evidence and action semantics are trustworthy.
3. **R2 diagnostic slice** unlocks focused domain expansion and UI integration against stable outputs.
4. **R3 evaluation** unlocks calibrated probability claims only after calibration evidence; RSI acceptance claims require the paired evaluation and persistence criteria to pass.
5. **R4 platform/product hardening** unlocks each adapter independently, only after its capability manifest, threat model, simulator tests and authorized real-device tests pass. UI and packaging work may proceed after the underlying state/output contracts stabilize.
6. **R5 pilot** unlocks only after safety, security, privacy and reliability review. The pilot remains restricted to its declared cohort and supported matrix.
7. **R6 public release** unlocks only after pilot exit, complete public-release evidence and a maintainer's explicit publication authorization.

Independent research, documentation, challenge authoring and UI prototypes may run in parallel. Implementation work that changes shared observation/state contracts must be serialized behind an agreed interface.

### Definition of “release ready”

All of these must be true:

- The actual release commit and build artifact are identified.
- The exact supported platform/device/version matrix is published.
- Every advertised live capability has at least one direct adapter integration test and one independent end-to-end scenario.
- No simulated result can enter the live evidence path.
- Every substantive technical claim has a reviewed, applicable source or an explicit unknown label.
- All permission-denied, unavailable, timeout, malformed, stale, unsupported, contradictory, low-resource and restart paths behave truthfully.
- No high-impact action is silently executed. Exact approval and postcondition verification are enforced.
- The full test suite and targeted adversarial suites have fresh output, with counts and skips.
- Accuracy, abstention, false positives, false negatives, calibration and verified recovery are evaluated on held-out cases with uncertainty intervals.
- CPU, memory, latency, storage and start-up measurements are taken on named target machines.
- The UI passes accessibility and usability qualification.
- Installer/update/uninstall/rollback, privacy controls, release notes and support boundaries are ready.
- An independent reviewer has reviewed the final diff and evidence.
- No unresolved critical/high safety issue is accepted by silently lowering a test threshold.

---

### Stage and version mapping

| Stage | Meaning | Version treatment |
|---|---|---|
| R0–R4 | Internal engineering and release-candidate qualification | No public version claim |
| R5 | Controlled pilot | 0.1.0 may identify a restricted internal/pilot build; do not describe it as a general public release |
| R6 | Public release | 1.0.0 only after all R6 gates and explicit publication authorization |

A version string, tag or installer name is not evidence that a release gate passed.

## 5. Quantitative evaluation and reporting

Do not optimize a single headline accuracy number. Report at least:

- Coverage: fraction of cases where KEN makes a supported diagnosis rather than abstaining.
- Selective risk: error rate among cases where KEN did make a diagnosis.
- False-positive and false-negative rates separately.
- Unsafe recommendation/action rate.
- Correct abstention rate and incorrect abstention rate.
- Post-action verified recovery rate, separately from user-confirmed success.
- Brier score or another proper scoring rule only where calibrated probabilities exist.
- Source traceability: eligible claims, supported claims, unsupported claims, excluded claims.
- Median and p95 latency; peak RSS; CPU; persistent storage; per-case probe count.
- Per-platform/per-device subgroup results; unknown/out-of-distribution cases remain visible.

For proportion metrics, use a stated confidence-interval method (Wilson score interval is a sensible default for binomial proportions). For baseline/candidate comparisons, use paired analysis on the same independent incident/device cases. Do not treat paraphrases, repeated runs of one incident or correlated telemetry as independent samples. Pre-register primary metrics, minimum meaningful improvement, safety non-inferiority margins, sample-size rationale and stopping criteria before the run.

Never choose thresholds after seeing which candidate wins.

---

## 6. Source and corpus strategy

Do not use 500,000 or 1,000,000 words as a quality target. An enormous scraped corpus would increase duplication, source conflicts, obsolete guidance, licensing risk and unreviewed claims. KEN is not an LLM that becomes more intelligent by storing more text.

Use a **curated evidence corpus** organized around:
- Device family/model/firmware/OS applicability.
- Symptom and component taxonomy.
- Fault mode and causal relationship.
- Diagnostic test and expected observation outcomes.
- Repair procedure, risk and preconditions.
- Postcondition verifier.
- Source claim, exact excerpt/section, revision and review status.
- Positive, negative, inconclusive and out-of-distribution cases.

Each claim passes: locate → inspect → extract → check applicability → record source provenance → review → add counterexample/negative test → validate → activate. Bulk imports stay draft until checked. Open-source licenses and attribution must be respected; no scraping behind logins or bypassing access restrictions.

Measure source quality by **claim support and applicability**, not tokens or words.

---

## 7. Failure-handling protocol — no dead ends, no bypass

Every task gets a primary route, a safe fallback and a stop condition. Claude must try a fallback when the primary route is unavailable, but must not turn fallback into a bypass of consent or safety.

| Failure | Allowed alternative | Prohibited shortcut |
|---|---|---|
| Vendor API unavailable | User-exported diagnostics, documented OS interface, guided observation | Guessing private endpoints or credential discovery |
| Device unsupported | Explain limitation; use configured hub/vendor app export | Broad scan or protocol guessing |
| BLE scan permission denied | Permission explanation or OS settings check | Repeated permission prompts or scanning through another process |
| NFC API unavailable | User displays/copies NDEF payload or skips | Hidden reads or tag writes |
| Simulator unavailable | MakeCode/Falstad/local Renode/mock adapter | Invented “live” output |
| Probability model lacks data | Ordinal evidence rubric and abstention | Made-up likelihoods or confidence increments |
| RSI candidate not isolated | Declarative proposal and deterministic non-executable evaluation | Running candidate code in production process |
| Benchmark sample too small | Report interval/uncertainty; collect more independent cases | Claiming statistical significance from tiny sample |
| Build/package fails | Keep tested source build or portable manual instructions with explicit limitation | Marking release-ready |
| Critical safety gate fails | Disable capability or delay release | Weakening gate or hiding test |

A blocked capability does not block unrelated safe work. A blocked task remains visibly blocked until the actual prerequisite is satisfied.

---

## 8. Governance and release reports

For every milestone, update:
- this roadmap's task statuses;
- `docs/REMEDIATION_ROADMAP.md`;
- `docs/EVIDENCE_AND_VERIFICATION_STANDARD.md` only when a reviewed contract change is required;
- `docs/RESEARCH_REFERENCES.md` or the delivery source register;
- the canonical KEN progress/decision files in the actual implementation checkout.

A final report must state exact starting/ending branch and HEAD, files changed, tests/commands and output, benchmark cohort and IDs, failures/skips, measured hardware, security/privacy scope, accepted/rejected RSI candidates, remaining limitations and release decision.

**No evidence, no completion claim. No verified artifact, no release claim.**
