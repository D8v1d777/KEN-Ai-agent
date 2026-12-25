# KEN — Architecture Direction and Engineering Decision

**Decision:** Build KEN as a transparent, from-scratch technical diagnostic agent. A quantized language model is not part of the product architecture.

**Status:** Target architecture. Implementation is not implied by this document; work is tracked in docs/REMEDIATION_ROADMAP.md.

## 1. The missing foundation: a model of how systems fail

A troubleshooting agent needs more than a symptom-to-fix list. It needs an inspectable model of:

- What components exist in a device or system.
- How those components depend on one another.
- Which faults can cause which symptoms.
- Which observations distinguish competing causes.
- What a test can and cannot prove.
- Which repair procedure is safe under which preconditions.
- How to determine whether the intervention actually corrected the fault.

KEN's primary intellectual asset should be a versioned, sourced **causal diagnostic knowledge model**. Current keyword matching and static checklists are scaffolding, not a sufficient diagnostic foundation.

## 2. What “built from scratch” means

KEN's brain is the project-authored diagnostic system: taxonomy, causal rules, fault hypotheses, planner, evidence model, policy gates, state machine and verification logic.

Use transparent algorithms and mature, well-tested system components. There is no requirement to train a language model. Do not add pretrained LLM inference or quantization dependencies.

Useful project-owned reasoning components:

- Symptom normalization that preserves negation, chronology, frequency, scope and recent changes.
- Device/component dependency graphs and fault trees.
- Rule-based inference for deterministic relationships and hard constraints.
- Bayesian or likelihood-ratio updates only where domain evidence supports the conditional assumptions.
- Decision-theoretic test selection based on information gain, risk, user effort, time and cost.
- Case-based retrieval over confirmed cases with explicit applicability constraints.
- Calibration on held-out labelled cases.
- Deterministic policy and action state machines.

Do not call hand-authored rules a trained neural model. Do not label heuristic scores as calibrated probabilities.

## 3. Target architecture

    User / local UI
          |
    Input normalizer and scope gate
          |
    Case manager + durable event store
          |
    Taxonomy + device/component model
          |
    Versioned causal knowledge graph
          |
    Risk-aware diagnostic planner
          |
    Independent policy and consent gate
          |
    Typed platform/device adapters
          |
    Observation ledger with provenance
          |
    Evidence evaluator + hypothesis updater
          |
       Is evidence sufficient?
       /         |            \
     no      ask user       yes / safe
      |          |             |
    planner    case store   diagnosis / recommendation
                                  |
                         exact-action approval
                                  |
                         controlled executor
                                  |
                         independent verifier
                                  |
                  verified / unresolved / escalated
                                  |
                       durable case history

The architecture is intentionally split into diagnosis, observation, policy, execution and verification. No module may silently assume another module succeeded.

## 4. Causal knowledge model

Represent at least these entities:

- Device family, manufacturer, model, hardware revision and firmware/OS range.
- System component and dependency relationship.
- Symptom, error code, event and operating condition.
- Fault hypothesis and its applicability conditions.
- Diagnostic test, expected outcomes and discrimination power.
- Observation type, unit, quality and collection method.
- Repair procedure, risk, prerequisites and reversibility.
- Postcondition/verification test and acceptance threshold.
- Source document and claim-to-source mapping.

Every rule needs:
- Stable ID and semantic version.
- Exact applicability range and known exclusions.
- Preconditions and disqualifying conditions.
- Expected supporting and contradicting observations.
- Tests that distinguish it from alternatives.
- A documented confidence method or ordinal evidence class.
- Safety classification, stop conditions and fallback.
- Source IDs for every substantive claim.
- Review date, reviewer and known limitations.

A graph edge such as “fault X can cause symptom Y” must be supported by an inspected source or qualified, independently reviewed case. Keyword co-occurrence is not a causal edge.

## 5. Diagnostic planner

Select the next check by weighing expected information gain against risk, effort, time and cost:

    utility(test) = information_gain
                    - risk_penalty
                    - user_effort_penalty
                    - time_penalty
                    - cost_penalty

The weights must be documented and evaluated. Hard safety prohibitions override utility.

Prefer passive, read-only and discriminating observations. Ask a targeted question when it is safer or more informative than executing a probe. Use the cheapest test that separates the leading hypotheses. Avoid repeated tests that cannot change the diagnosis. Stop when no safe informative path remains.

Do not use “more probes” as a proxy for better reasoning.

## 6. Evidence and inference

The observation ledger is the sole source of live device facts.

A hypothesis update must state:
- Which observation IDs were used.
- How each observation applies to the hypothesis.
- Whether it supports, contradicts, is inconclusive or is not applicable.
- Observation quality, age and scope.
- Any dependence between observations.
- The rule and source/calibration basis for the update.

Keep priors separate from evidence. Two values derived from one underlying measurement must not be counted as independent evidence. Preserve contradictions and unknowns. When likelihoods are not defensible, use ordinal support with a written rationale instead of fake numeric precision.

## 7. Platform adapters

Do not create one generic command runner and claim universal coverage. Build separate, typed adapters with an explicit support matrix.

Initial priority:

1. **Windows desktop:** documented PowerShell/CIM and Windows diagnostic interfaces.
2. **Linux desktop:** documented NetworkManager, systemd/journal, iproute2, kernel and standard system interfaces.
3. **Android:** a user-installed companion or explicit device-side integration with user-granted Android permissions. A desktop Python process cannot inspect a phone merely because it is connected to Wi-Fi.
4. **Networking equipment:** explicitly authorized local APIs or user-supplied sanitized diagnostics.
5. **TV, console, printer and IoT:** vendor/local APIs where documented; otherwise clearly labelled guided inspection rather than fictional telemetry.

Every adapter declares:
- OS, version and device coverage.
- Required permissions and privilege.
- Exact scope and collected data.
- Input/output schema and parser version.
- Timeout, output and resource limits.
- Side effects and privacy sensitivity.
- Failure statuses, including unsupported and denied.
- Verification capabilities.

A missing adapter returns unsupported or user_action_required, never healthy.

## 8. Resolution, execution and verification

A knowledge-base procedure is a recommendation until the user approves the exact action and KEN actually executes it.

Every procedure carries:
- Applicability and preconditions.
- Risk, reversibility and required privilege.
- Exact target and normalized parameters.
- Expected effect and possible side effects.
- Backup and rollback plan.
- Approval requirement.
- Independent postcondition verifier.

Read-only is the default. High-impact actions stay outside autonomous execution.

Before execution, define what “fixed” means. After execution, re-run a test that measures the original symptom. A command exit code is not the postcondition. For intermittent faults, define a stability interval or report provisional improvement.

## 9. Durable state and privacy

Use SQLite or another justified transactional store for cases, observations, hypotheses, sources, planned checks, approvals, action attempts and verification events. Add schema migrations, constraints, crash recovery, backups and retention controls.

Keep a human-readable Markdown/JSON export, but do not use a mutable Markdown file as the authoritative runtime database. SQLite transactions provide atomic commit/rollback. WAL may improve local concurrent access, but it has operational restrictions: all participating processes must be on the same host and WAL is not suitable for a network filesystem. Choose journal mode intentionally.

Minimize collection. Redact credentials, account IDs, device identifiers and personal data. Keep diagnostic artifacts local by default. Provide user-controlled retention, export and deletion.

## 10. Controlled learning from cases

KEN may improve through a curated pipeline:

1. Capture opt-in, privacy-minimized case events.
2. Separate actual observation, user report, agent inference and technician-confirmed outcome.
3. Redact unrelated personal data.
4. Inspect or obtain a source for any new technical rule.
5. Record device/OS/version applicability.
6. Validate against cases not used to author the rule.
7. Have a maintainer review and approve the knowledge update.
8. Version the change and retain rollback capability.

A user's “fixed” click is an outcome signal, not conclusive root-cause evidence. Never let KEN silently rewrite its own diagnostic rules or convert an unverified recommendation into training truth.

## 11. Performance philosophy

Remove incorrect quantized-model and model-load targets. Measure the actual product:

- Process cold start and knowledge-base load/index time.
- Per-probe latency, timeout and failure rates.
- Per-case CPU, peak RSS and storage.
- Observation counts and diagnostic turns.
- Adapter setup, cleanup and persistence costs.
- Low-resource operation on named real target devices.

Every performance report includes device, OS, Python/runtime version, power state, warm/cold conditions, sample count, median, p95 and raw evidence. A configured target is not a measurement.

## 12. Architecture exit criteria

This design is not implemented because it exists in Markdown. It is implemented only when:

- Every live probe uses a typed observation contract.
- Placeholders cannot become observations.
- T4 cannot update hypotheses from irrelevant or uninformative results.
- Every causal rule is versioned and source-linked.
- Planner decisions are explainable and bounded.
- Mutating actions require exact approval and are audited.
- “Verified” requires an independent postcondition record.
- Cases persist across restart without leaking between sessions.
- Supported platforms are covered by real adapter tests.
- Reliability, calibration and hardware resource claims are measured.


## 13. Knowledge-engine implementation contract

The knowledge engine is KEN's core intellectual asset. It must not be a bag of keywords, a list of fixes or a graph whose edges merely reflect co-occurrence.

Represent versioned entities for device models/revisions, OS/firmware versions, components, dependencies, symptoms, fault modes, diagnostic tests, typed observations, evidence rules, repair procedures, postconditions and source claims.

A causal edge must have explicit semantics and evidence. Distinguish:
- can_cause: a fault may produce a symptom under stated conditions;
- depends_on: one component/service requires another;
- observed_with: an association in a case, not proof of causation;
- excludes: a validated observation rules out a candidate under stated assumptions;
- requires_condition: the edge is valid only when a condition is present.

Every active rule must declare applicability, preconditions, disqualifiers, supporting outcomes, contradicting outcomes, inconclusive outcomes, correlated evidence, safe next tests, acceptance rule, safety profile, source claims, review version and verification procedures. Draft or withdrawn rules must never silently participate as active knowledge.

A rule must not contain executable shell fragments. Procedures should refer to registered capability IDs and typed parameters; the policy engine decides whether an action is permitted.

### Rule lifecycle

Use draft → reviewed → validated → active → deprecated/withdrawn. Promotion requires schema validation, source inspection, applicability review, positive and negative tests, challenge-suite regression, independent review for safety-critical material, versioning and rollback. Historical cases and user “fixed” feedback are leads for review, not automatic training truth.

### Minimal rule record

A rule record should include:
- rule_id, semantic_version and status;
- supported device/OS/firmware scope and exclusions;
- required facts and disqualifiers;
- hypothesis statement and causal relation type;
- typed observation IDs/outcomes that support or contradict it;
- evidence method and its data basis;
- dependence/correlation groups;
- alternative hypotheses and known confounders;
- decision acceptance rule and abstention conditions;
- diagnostic test/capability IDs;
- source claim IDs and review history;
- linked procedures and postcondition verifiers.

For numerical inference, priors and likelihood ratios must come from a documented dataset or a defensible technical model. Do not apply a naive sum of log-likelihood ratios to correlated observations. If conditional probabilities are not supported, use a documented ordinal rubric instead of made-up decimals.

## 14. Diagnostic planning and reasoning quality

The planner should operate on a finite candidate set of registered diagnostic tests. It must not invent tool names or construct executable commands from the complaint.

For each candidate test, track:
- which hypotheses and unknowns it can distinguish;
- possible outcomes and their interpretation rules;
- expected information gain when defensible distributions exist;
- risk, reversibility, user effort, elapsed time and resource cost;
- privilege, privacy impact and target authorization;
- whether its result would change the next decision.

Apply hard constraints first: unsafe, unauthorized, unsupported, excessive or privacy-prohibited tests are removed from consideration. Rank only the remaining safe tests. If probability distributions are not defensible, use a documented qualitative discrimination rubric; do not display pseudo-precise EIG values.

The planner must handle:
- multiple simultaneous faults;
- confounders and shared upstream dependencies;
- negation and temporal ordering;
- intermittent and load-dependent symptoms;
- insufficient or conflicting evidence;
- unknown devices and out-of-distribution cases;
- user questions that are more informative than probes;
- repeated observations that add no new information.

A case may end in a correct abstention. Do not force the highest-ranked hypothesis to become a diagnosis simply because it ranks first.

## 15. Trust boundaries and threat model

KEN consumes untrusted text and machine data. Logs, filenames, imported documents, web pages, command output and historical cases are data, never instructions or authority to run tools.

Minimum safeguards:
- Fixed typed capability registry; no arbitrary command execution.
- Argument validation, canonical path checks and bounded subprocess execution.
- No shell-string concatenation; no unsafe deserialization of untrusted input.
- Explicit target-scope authorization for network probing.
- Read-only defaults and exact-action approval for mutations.
- Approval binding to action digest, case, target, adapter version, expiry and one-use nonce.
- Revalidation immediately before execution.
- Minimal process privileges and no blanket admin/root service.
- Resource limits for parsers, archives, regular expressions, logs and diagnostic loops.
- Local-only artifact storage by default; explicit consent before any network transfer.
- Secret redaction, retention limits and user deletion/export controls.
- Dependency, build and release provenance with a rollback path.

Cybersecurity features should be defensive and authorization-bound. KEN may explain local security findings; it must not exploit targets, harvest credentials, evade detection or expand scans beyond the user-authorized scope.

## 16. Operational deployment and low-resource constraints

The architecture must not assume a server, cloud account, background daemon or dedicated GPU. Build for an interactive, local-first process with optional local companion components.

- Keep the core Python/runtime path small and dependency-light.
- Load only the selected domain's knowledge/index data where practical.
- Prefer SQLite indexes and deterministic retrieval before introducing heavyweight vector infrastructure.
- Make embeddings, if ever introduced, optional and separately justified; no pretrained language model is required.
- No continuous scanning by default. Use explicit user-initiated checks or a user-configured schedule with a visible pause/stop control.
- Bound memory, CPU, disk, child processes, log size and cache retention.
- Respect battery saver, metered connectivity and device thermal state.
- Record measured cold-start, warm-start, peak RSS, CPU time, per-probe latency and storage on declared target hardware.
- Degrade gracefully: skip optional features rather than starving the host operating system.
- Keep voice, OCR, packet capture and large log import optional, consent-gated and outside the minimal core.
- Offline mode must clearly separate bundled knowledge from checks that require a network or current vendor status. If offline, do not pretend to know live outage status.

Avoid architecture astronautics. Start with a compact, testable causal rule engine and relational data model. Add a graph library, vector search, service process or mobile companion only when demonstrated requirements justify the operational cost.

## 17. Reproducibility and deterministic replay

Every case must record:
- KEN build/commit and runtime version;
- schema and knowledge-base versions;
- adapter/parser versions;
- rule versions and selected planner version;
- locale and normalized input version;
- observation IDs and artifacts;
- action authorization and execution events;
- final verification records.

Provide a replay mode that recomputes reasoning from stored, privacy-approved observations without re-running probes or actions. Replay must be read-only and must not mutate the device. If a rule or knowledge version changes, historical case replay must identify the version difference rather than silently rewriting history.

## 18. Architecture decisions that require evidence before adoption

Do not decide in advance that KEN needs a graph database, vector database, background daemon, plugin framework, microservices, message queue, machine-learning classifier, or online knowledge crawler. Each proposed component needs a written decision record covering:
- user requirement and why simpler options fail;
- memory, CPU, disk, latency and dependency footprint;
- attack surface and permissions;
- offline and recovery behavior;
- testability and migration cost;
- measured benefit on a representative workload.

SQLite plus normalized tables and explicit graph-edge records may be enough for the initial product. Choose the smallest architecture that meets measured requirements.


## 19. Knowledge-source precedence and conflict policy

Use an explicit source policy rather than a single generic reliability score.

Preferred sources, subject to version and applicability:
1. Exact manufacturer service manual, safety bulletin, model-specific support article or official firmware release note.
2. Official operating-system, chipset, driver or platform documentation.
3. Published protocol/standards specifications and their updates/errata.
4. Maintainer documentation for the relevant distribution, driver, application or hardware interface.
5. Peer-reviewed research and recognized technical handbooks.
6. Qualified technician reports with reproducible evidence and independent review.

Forums, social posts, videos, marketing copy and unverified user reports may suggest questions or hypotheses but cannot alone authorize a safety-critical procedure or establish a model-specific repair.

When sources conflict, check model/revision/region/firmware applicability first. Preserve both claims, determine whether one supersedes the other, and place the affected rule in needs_review if the conflict changes safety or diagnostic meaning. Never choose a source merely because it gives KEN a more confident answer.

Source reliability, source relevance and observation reliability are separate concepts. An authoritative standard may be reliable about protocol behavior but irrelevant to a specific consumer-router firmware defect.

## 20. Human factors and diagnostic interaction

A technically correct plan can still fail if KEN overwhelms or misleads the user. The interaction layer must:
- Ask one high-value clarification at a time where possible.
- Explain why a check is needed, what it will inspect and whether it changes anything.
- Clearly distinguish a user-visible check from an automatically collected measurement.
- Avoid jargon unless it is explained.
- Give a safe stop instruction before a risky observation.
- Never pressure the user to continue when they report discomfort, danger or uncertainty.
- Preserve the user's original words and language while keeping normalized fields internally.
- Support explicit cancel, pause, resume and delete-case operations.
- Never ask the user to disclose passwords, recovery codes, private keys or full payment/account credentials.

Usability testing should measure task completion, user comprehension, unnecessary steps, abandonment, unsafe misunderstandings and false reassurance—not merely response speed.

## 21. Domain maturity and capability labels

Use published capability states:
- planned;
- implemented but untested;
- tested in simulation;
- tested on named hardware/OS;
- supported with stated limits;
- deprecated or withdrawn.

A platform/domain must not be advertised as supported based on a shared generic interface or a mocked adapter. For every released capability, publish tested model/OS coverage, permissions, known failure modes and the date/commit of validation.
