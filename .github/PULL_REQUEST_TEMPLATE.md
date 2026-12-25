# KEN change review

## Defect and user impact
- What concrete defect or capability gap is addressed?
- Reproduction steps or failing test:
- Affected device/platform/version:

## Evidence and research
- [ ] I read AGENTS.md and the relevant architecture/evidence/roadmap docs.
- [ ] I inspected applicable primary vendor/OS/standards references.
- [ ] Exact source links, applicability and claims are recorded.
- [ ] No source ID, telemetry, test pass or repair outcome was invented.
- Links:

## Implementation and safety
- [ ] Probe invocation status is separate from observation status.
- [ ] Placeholder, empty, denied, stale and unsupported results cannot become healthy observations.
- [ ] Hypothesis updates use relevant evidence and preserve contradictions.
- [ ] User-reported, inferred, simulated and directly observed facts remain distinct.
- [ ] Mutations are read-only by default and require exact-action approval.
- [ ] Recommendation, execution and verification are separate lifecycle states.
- [ ] A “verified” result has an independent postcondition test.
- [ ] No secret or unnecessary user data is logged.

## Tests actually run
| Command / case | Result | Environment | Evidence |
|---|---|---|---|
| | | | |

- [ ] Unit and contract tests
- [ ] Negative and fault-injection tests
- [ ] Permission-denied / unsupported / timeout tests
- [ ] Relevant challenge-suite cases
- [ ] Restart/persistence tests, if affected
- [ ] Real hardware tests, if capability claims depend on hardware

## Benchmark honesty
- Real cases:
- Simulated cases:
- Passed / failed / blocked / skipped:
- False positives:
- False negatives:
- Verification outcomes:
- Measurements and hardware:
- Limitations:

## Risk and rollout
- Migration/rollback:
- Safety risk:
- Remaining limitations:

## Completion statement
Explain exactly what is implemented and proven. Do not claim production readiness based only on mocks, static inspection or synthetic simulations.
