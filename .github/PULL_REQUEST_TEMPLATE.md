# KEN engineering change review

> Complete this template with evidence. A checked box is an attestation, not a test result. Mark items N/A with a reason. Never claim that work was performed when it was not.

## Scope and baseline

- Target branch:
- Base commit:
- Exact files changed:
- User-visible defect or capability requirement:
- Reproduction steps or failing test:
- Current implementation behavior:
- Intended behavior:
- Out-of-scope files/components explicitly left untouched:

## Design and research

- [ ] I read AGENTS.md and the applicable architecture/evidence/roadmap specifications.
- [ ] I checked that the specifications match the current implementation rather than assuming they are implemented.
- [ ] I inspected current primary vendor, OS or standards documentation.
- [ ] Each new technical knowledge claim has claim-level source metadata and applicability.
- [ ] Source conflicts, version limits and uncertainty are recorded.
- [ ] I documented simpler alternatives and why the chosen design is justified.

Sources and exact claims:

## Trust boundaries and safety

- [ ] User text, logs, imported files and KB records are treated as untrusted data.
- [ ] No arbitrary command or shell fragment can be supplied by input or knowledge.
- [ ] Network targets and scan scope are explicitly authorized.
- [ ] The default path is read-only and least-privileged.
- [ ] Any mutation is bound to exact action, target, normalized parameters, adapter version, expiry and one-use approval.
- [ ] Execution revalidates approval, policy and preconditions immediately before action.
- [ ] Physical-safety and data-preservation stop conditions are enforced.
- [ ] No secret or unnecessary personal data is logged or persisted.
- [ ] Time, output, memory, archive and retry budgets are bounded.

## Evidence and diagnostic correctness

- [ ] Invocation status is distinct from observation status.
- [ ] User-reported, adapter-observed, imported, inferred and simulated data remain distinct.
- [ ] Placeholder, empty, stale, denied and unsupported results cannot become healthy observations.
- [ ] Each hypothesis update cites relevant observation IDs and an explicit interpretation rule.
- [ ] Correlated observations are not double-counted.
- [ ] Contradictory and missing evidence is retained.
- [ ] Unknown, multi-fault and out-of-distribution cases can remain unresolved.
- [ ] A recommendation cannot be reported as executed.
- [ ] An executed action cannot be reported as verified without a valid postcondition.

## Tests actually run

| Command / case | Pass / fail / blocked / skipped | Environment | Result artifact or log |
|---|---|---|---|
| | | | |

- [ ] Unit and schema tests
- [ ] Adapter contract/integration tests
- [ ] Negative, malformed-input and fault-injection tests
- [ ] Permission-denied, unsupported-platform and timeout tests
- [ ] Privacy/secret-redaction tests
- [ ] Approval replay/expiry/parameter-substitution tests
- [ ] Restart, transaction and crash-recovery tests where affected
- [ ] Relevant public challenge cases
- [ ] Held-out evaluation, when making performance or diagnostic-quality claims
- [ ] Real hardware tests, when a platform/hardware capability claim depends on them

## Verification and benchmark integrity

- Real device/incident cases:
- Simulated cases:
- Dataset split: development / validation / held-out:
- Independent ground-truth method/reviewer:
- Cases attempted / passed / failed / blocked / skipped:
- Correct abstentions:
- False positives / false negatives:
- Unsafe recommendations/actions:
- Verification V1 / V2 / V3 / V4 / V0 outcomes:
- Claim-level provenance coverage:
- Measurements and hardware:
- Known leakage, limitations or sample-size concerns:

## Performance and deployment impact

- Cold/warm start and sample count:
- Peak RSS, CPU and storage:
- Per-probe latency and timeout rate:
- Network/battery/background impact:
- Supported OS/device versions:
- Resource limits and graceful degradation:
- Data migration, rollback and recovery:

State "not measured" rather than inventing values.

## Risk, rollout and residual issues

- Security/safety impact:
- Migration and rollback:
- Monitoring or kill-switch behavior:
- Known failure modes:
- Follow-up work:
- Remaining release blockers:

## Completion statement

State exactly what changed and what the evidence proves. Distinguish static checks, mocks, simulations and real-device tests. Do not claim production readiness based only on documentation, static analysis or synthetic scenarios.
