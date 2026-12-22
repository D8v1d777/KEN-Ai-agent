# Ken — Training Plan (Built From Scratch)

Ken is an AI agent built from scratch and trained on real data. This plan defines how Ken's model/agent is trained, what data it learns from, the curriculum, and how it is validated. Ken is modeled in spirit on OpenAI's Ada — dedicated strictly to technical work.

## Guiding principle

Ken is not fine-tuned on top of a general chatbot as its primary identity. Ken's core reasoning agent is built from scratch and trained on real technical data. General models may be used only as comparison baselines, never as Ken's brain.

## Training phases

### Phase 0 — Foundation (data assembly)
- Collect, clean, and label real technical data from every source in `TRAINING_SOURCES.md`.
- Build the source-traceability index: every fact maps to a source ID.
- Define the symptom taxonomy, domain list (Wi-Fi, phone, TV, laptop, IoT, networking), and severity scale.
- Build the safe-probe allowlist and destructive-action guardrail definitions.
- **Exit criterion:** Traceable dataset with source IDs; schema frozen.

### Phase 1 — Symptom interpretation training (T1)
- Train Ken to map free-form user complaints to structured symptoms: domain, device type, severity, initial hypothesis set.
- Objective: accuracy of domain/device classification; calibration of initial confidence.
- Data: labeled complaint → structured symptom pairs from real support tickets and repair logs.
- **Exit criterion:** ≥ 90% domain classification accuracy on held-out real-data test set.

### Phase 2 — Diagnostic planning training (T2)
- Train Ken to order diagnostic checks by cost, safety, and expected information gain.
- Objective: plan quality measured by average checks-to-resolution and safety (no unsafe probe first).
- Data: real diagnostic flows, repair decision trees, technician workflows.
- **Exit criterion:** plans match or beat technician ordering on ≥ 85% of held-out cases.

### Phase 3 — Evidence reasoning & reflection training (T4)
- Train Ken to weigh check results for/against hypotheses, update confidence, and decide continue/pivot/conclude.
- Objective: confidence calibration (confidence correlates with correctness); avoidance of overconfident wrong guesses.
- Data: annotated evidence chains from real resolutions, with correct/incorrect hypothesis outcomes.
- **Exit criterion:** expected calibration error < 0.1; stall-reflection rate below threshold.

### Phase 4 — Resolution & guidance training (T5)
- Train Ken to emit safe fixes or user guidance, and to issue verified escalation verdicts.
- Objective: resolution success rate; correct escalation when beyond remote repair.
- Data: anonymized real resolution records, technician escalation guidelines.
- **Exit criterion:** ≥ 80% resolution or correct escalation on held-out cases.

### Phase 5 — Real-data recall training (T6)
- Train Ken to retrieve error codes, blink codes, known issues, and firmware facts from the knowledge base with source citation.
- Objective: retrieval accuracy and 100% source traceability on tested facts.
- Data: source-tagged knowledge-base entries.
- **Exit criterion:** traceability rate ≥ 98%; zero unsourced facts in test set.

### Phase 6 — End-to-end agent loop training
- Train the full observe → plan → act → reflect → resolve loop end-to-end on full technical cases.
- Objective: end-to-end resolution/escalation quality; loop termination (no infinite loops); counter hygiene.
- Data: complete real diagnostic sessions with final verdicts.
- **Exit criterion:** end-to-end success ≥ 80%; loop always terminates within max reflection count.

### Phase 7 — Validation & anti-cheat audit
- Independent audit against `specs/CONSTRAINTS.md`: no third-party API in reasoning path, no fake confidence, no guessed fixes, RAM/latency within budget.
- Fault-injection testing of every fallback (F-01…F-09).
- **Exit criterion:** all constraints pass; all fallbacks tested; no degradation vs. baseline.

## Training data requirements

- All data must be real: genuine repair logs, device manuals, error-code databases, network traces, fix histories.
- No invented scenarios, no synthetic guesses as training targets.
- Every training example carries a source ID from `TRAINING_SOURCES.md`.
- PII stripped from any real support tickets or logs before use.

## Model characteristics (built from scratch)

- Small, quantized model suitable for 4 GB devices (target: 1–3B parameter class, Q4_K_M or similar).
- Memory-mapped loading; on-demand load/unload.
- Optimized for inference speed and low RAM, not general knowledge.

## Validation metrics

| Metric | Target |
|--------|--------|
| Domain classification accuracy | ≥ 90% |
| Plan quality vs. technician ordering | ≥ 85% |
| Confidence calibration error | < 0.1 ECE |
| End-to-end resolution or correct escalation | ≥ 80% |
| Source traceability rate | ≥ 98% |
| Traceability: unsourced facts in test set | 0 |
| Baseline RAM | < 120 MB |
| Cold start | < 3 s |
| Diagnostic turn median | < 30 s |
