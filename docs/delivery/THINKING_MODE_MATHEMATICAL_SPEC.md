# KEN — Inspectable Thinking Mode: Mathematical Specification

**Status:** Proposed mathematical design; not an implemented algorithm and not a claim of calibrated intelligence.  
**Goal:** Give KEN a transparent decision procedure for maintaining hypotheses, choosing the next safe observation, deciding when to abstain and evaluating candidate improvements.

This specification uses established ideas from information theory, Bayesian decision theory, partially observable decision processes, active learning and proper scoring rules. It does not claim that one formula creates general intelligence. KEN's diagnostic reasoning remains project-authored and inspectable under the repository contract.

---

## 1. State representation

Let:

- \(H=\{h_1,\ldots,h_m,h_{\bot}\}\) be the finite set of registered fault hypotheses plus an explicit unknown/out-of-distribution hypothesis \(h_{\bot}\).
- \(E=\{e_1,\ldots,e_n\}\) be the eligible evidence records.
- \(T=\{t_1,\ldots,t_k\}\) be registered diagnostic tests/capabilities.
- \(D\) be the possible diagnostic decisions: continue testing, ask a user question, recommend a sourced procedure, defer, abstain, or escalate.
- \(s\) be the current case state, including authorized target scope, platform, time, permissions and resource budgets.
- \(b(h)\) be a probability belief over hypotheses only when the model has defensible priors and likelihoods for the declared applicability range.

Evidence origin is not interchangeable. A live observation, user report, source-backed rule, historical case and simulation have different roles. Simulation records are excluded from real-world hypothesis calibration and production metrics.

### Bayesian update when the assumptions are justified

For an observation \(e\):

\[
P(h\mid e,E)=\frac{P(e\mid h,E)P(h\mid E)}
{\sum_{h'\in H}P(e\mid h',E)P(h'\mid E)}
\]

Use the full conditional form where evidence is dependent. A simplified product of likelihoods is permitted only when conditional-independence assumptions are defensible and recorded. Never count two values derived from the same underlying sensor/log line as two independent observations.

When priors or likelihoods are not supported by a labelled dataset, an inspected engineering model or a defensible physical model, KEN must use an ordinal support rubric (supports / contradicts / inconclusive / not applicable) rather than output fake probabilities. If the posterior denominator is zero or the observation is impossible under every registered hypothesis, return a model/evidence inconsistency and preserve the unknown state; do not divide by zero or silently renormalize fabricated values.

## 2. Uncertainty measure

For a valid categorical belief distribution \(b\), use Shannon entropy:

\[
H(b)=-\sum_{h\in H}b(h)\log_2 b(h)
\]

with \(0\log_2 0:=0\). Entropy is an uncertainty measure over the declared hypothesis set; it is not a measure of truth, intelligence or diagnostic correctness.

For a candidate test \(t\) with possible outcomes \(o\), expected information gain is:

\[
\operatorname{EIG}(t\mid E)
=H(b(\cdot\mid E))
-\sum_{o\in O_t}P(o\mid E,t)\,
H(b(\cdot\mid E,o,t))
\]

The distribution \(P(o\mid E,t)\) must come from a documented model or validation dataset. If not available, do not manufacture an EIG number; use an ordinal discrimination estimate and state its basis.

## 3. Decision-theoretic test selection

Information gain alone can recommend an expensive, risky or useless test. KEN should rank only a finite set of registered and authorized candidates.

First apply hard gates:

\[
T_{\mathrm{safe}}(s)=\{t\in T:
\mathrm{registered}(t)\land
\mathrm{authorized}(t,s)\land
\mathrm{supported}(t,s)\land
\mathrm{withinBudget}(t,s)\land
\mathrm{policyAllows}(t,s)\}
\]

A test failing any gate is removed; no weighted score can override a hard prohibition.

For the remaining candidates, define:

\[
\begin{aligned}
J(t\mid E,s)= {} &
\widetilde{\operatorname{VOI}}(t\mid E,s)\\
&-\lambda_r \widetilde{R}(t,s)
-\lambda_u \widetilde{U}(t,s)
-\lambda_\tau \widetilde{\Tau}(t,s)
-\lambda_c \widetilde{C}(t,s)
-\lambda_p \widetilde{P}(t,s)
\end{aligned}
\]

where all terms are normalized on documented scales before weights are applied:

- \(\widetilde{\operatorname{VOI}}\): expected improvement in the quality of the eventual decision.
- \(\widetilde{R}\): safety/security risk.
- \(\widetilde{U}\): user effort and disruption.
- \(\widetilde{\Tau}\): elapsed time.
- \(\widetilde{C}\): CPU, memory, storage and monetary/resource cost.
- \(\widetilde{P}\): privacy exposure/data sensitivity.
- \(\lambda_*\): versioned cost weights justified by product policy and evaluation, normalized on documented scales and frozen before held-out evaluation.

EIG is retained as an explanatory uncertainty-reduction metric, not added to VOI in the same objective. This avoids double-counting overlapping benefits. If a later implementation chooses EIG instead of VOI as its primary objective, that is a separately versioned policy decision with its own evaluation; do not combine both by default.

Expected value of sample information (EVSI/VOI) is:

\[
\operatorname{VOI}(t)=
\sum_o P(o\mid E,t)\max_{d\in D_{\mathrm{safe}}}
\mathbb{E}[U(d,H)\mid E,o,t]
-
\max_{d\in D_{\mathrm{safe}}}
\mathbb{E}[U(d,H)\mid E]
\]

Include the options to ask the user, defer, abstain or escalate safely in the decision set, so the planner can choose not to act when new information is not worth its cost. Costs are applied in J, not hidden inside VOI. No numeric ranking is allowed when the required outcome distributions or cost scales are unsupported; use a documented ordinal ranking and state why.

Then, only when the safe candidate set is non-empty:

\[
t^*=
\begin{cases}
\arg\max_{t\in T_{\mathrm{safe}}(s)}J(t\mid E,s),
& \text{if } \max_{t\in T_{\mathrm{safe}}(s)}J(t\mid E,s)>\theta_{\mathrm{continue}}\\
\text{ask user / abstain / escalate},
& \text{otherwise}
\end{cases}
\]

If the safe set is empty, do not evaluate an argmax over an empty set: select the safest applicable user question, abstain or escalate with the exact exclusion reason.

The threshold \(\theta_{\mathrm{continue}}\) is a versioned policy parameter established on development data before held-out evaluation. It is not a magic universal constant. Hard safety/authorization gates always dominate the score. The system must stop when budgets, safety constraints or evidence quality prevent further useful inspection.

## 4. Hypothesis evaluation and confidence discipline

A candidate hypothesis is not accepted because it has the highest score. It must satisfy all of:

1. Applicable device/platform/version scope.
2. At least one eligible discriminating evidence item.
3. No unresolved disqualifying contradiction.
4. No duplicate counting of correlated evidence.
5. Documented rule and source basis.
6. Required independent verifier, if the decision concerns repair completion.
7. Minimum evidence and calibration requirements for the type of claim.

If likelihood ratios are justified, log-odds form may be used:

\[
\log\frac{P(h\mid E)}{1-P(h\mid E)}
=
\log\frac{P(h)}{1-P(h)}
+\sum_j \log LR_j
\]

only for conditionally independent eligible evidence groups. Correlated evidence requires a joint likelihood model or one grouped contribution. Within a correlation group, either model the joint likelihood or use one group-level contribution. Do not assign a fixed `+0.1` confidence increment per positive observation.

When numeric calibration is unavailable, expose an ordinal evidence level and the specific observations that support or contradict the hypothesis. Never label a heuristic score “probability”.

## 5. Calibration and evaluation

For binary outcomes, the Brier score is:

\[
BS=\frac{1}{N}\sum_{i=1}^{N}(p_i-y_i)^2
\]

where \(p_i\) is KEN's predicted probability and \(y_i\in\{0,1\}\) is the independently adjudicated outcome. Lower is better. For multiclass cases, use the sum of squared errors across classes with a documented convention. Proper scoring rules reward honest probability estimates; a visually confident score is not evidence of calibration.

For a measured success proportion \(\hat p=x/n\), report a Wilson confidence interval (rather than presenting a tiny-sample percentage as precise):

\[
\frac{\hat p+\frac{z^2}{2n}\ \pm\
z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}
{1+\frac{z^2}{n}}
\]

Use the \(z\) value matching the declared confidence level. Report \(x\), \(n\), interval and exclusions.

For paired baseline/candidate comparison, use the same independently sampled incident/device case IDs and equivalent conditions, budgets and adapters. Define the metric so that positive \(\Delta_i\) always means improvement; invert lower-is-better metrics before calculating it. Pre-register the primary metric, minimum meaningful improvement and safety non-inferiority margins. Use a paired bootstrap clustered at the independent incident/device level, or an appropriate paired test; do not treat paraphrases, repeated runs of one incident or dependent sensor readings as independent cases.

## 6. RSI candidate acceptance

Let \(M_0(i)\) and \(M_1(i)\) be the pre-registered outcome metric for baseline and candidate on the same held-out case \(i\). Define paired delta:

\[
\Delta_i=M_1(i)-M_0(i),\qquad
\bar{\Delta}=\frac{1}{N}\sum_i\Delta_i
\]

Accept a candidate only if the minimum independent sample-size rationale and the pre-registered stopping rule were met, and:

- the lower bound of a preselected uncertainty interval for \(\bar{\Delta}\) exceeds the pre-registered minimum meaningful improvement (or passes a pre-registered non-inferiority rule when improvement is a reduction);
- no safety-critical metric crosses its allowed harm margin;
- no source/provenance, privacy, authorization or resource invariant regresses;
- the test cohort and oracle were not used to author/tune the candidate;
- the candidate and baseline used equivalent inputs, budgets and environmental conditions;
- the result is persisted with source revision, candidate digest, test set ID, seeds, metrics, uncertainty and decision rationale;
- later-cycle reuse is demonstrated without duplicating prior evidence or side effects.

No number of simulation passes establishes real-world diagnostic accuracy. Simulation-only candidates remain tagged simulation-qualified.

## 7. Practical selection algorithm

Implement the decision procedure in this order; do not skip gates to improve a score:

1. Validate the case, target scope, observation provenance, freshness and adapter/parser versions.
2. Exclude simulated, stale, malformed, denied, unsupported, duplicated and out-of-scope evidence from live inference; preserve their records and reasons.
3. Group dependent evidence by common source/sensor/event. Update hypotheses using the joint model or one group-level contribution.
4. Include an explicit unknown/out-of-distribution hypothesis. Abstain when all registered causes are weak, contradictory or inapplicable.
5. Enumerate only registered tests. Remove tests that fail authorization, platform support, safety, privacy, time or resource gates.
6. Rank remaining tests by VOI-minus-cost only when the distributions and normalized costs are defensible; otherwise use a documented ordinal rule.
7. Select the next safe test only when its score exceeds the pre-registered threshold. Otherwise ask one discriminating user question, abstain or escalate.
8. Persist the decision record, result, fallback and stop reason. Enforce the hard turn/probe/time/output/resource budgets.

A concise user-visible rationale should state the selected check, why it discriminates, what permission or effort it requires, what it cannot prove and the safe fallback. This is a decision summary, not private chain-of-thought.

## 8. Bounded thinking loop

\[
\text{Observe}\rightarrow
\text{Validate provenance}\rightarrow
\text{Update belief/support}\rightarrow
\text{Filter safe actions}\rightarrow
\text{Rank}\rightarrow
\text{Act or ask}\rightarrow
\text{Verify}\rightarrow
\text{Persist}
\]

Every loop consumes explicit budgets:

\[
B=(B_{\mathrm{turns}},B_{\mathrm{probes}},B_{\mathrm{time}},
B_{\mathrm{RSS}},B_{\mathrm{output}},B_{\mathrm{network}})
\]

When any budget is exhausted, the loop terminates with the exact reason and returns a useful partial result. A retry must have a new hypothesis about the failure and a bounded retry key; repeating the same failing probe unchanged is not recovery.

## 9. Machine-readable audit record

Each selected test should persist at minimum:

- case ID, decision ID, timestamp, algorithm version;
- registered test/capability ID and scope;
- evidence IDs and dependency/correlation groups considered;
- hard-gate results and why alternatives were excluded;
- normalized cost/risk/effort/time/privacy terms;
- EIG/VOI values or reason numeric estimates were unavailable;
- selected candidate and score policy version;
- user approval state where applicable;
- output status, observation provenance and fallback;
- verification result and next state.

Expose a concise user-facing explanation: “I chose this check because it safely distinguishes A from B; it needs permission X; if unavailable, I will use alternative Y.” Do not output hidden/private chain-of-thought. The audit is a structured record of decisions, evidence and policy, not a transcript of unbounded internal narration.

## 10. Implementation order

1. Implement typed inputs/outputs and evidence grouping.
2. Add deterministic rule-based filtering and stop conditions.
3. Implement ordinal scoring first if no calibrated probability dataset exists.
4. Add entropy/EIG only after priors/outcome likelihoods are defensible.
5. Add VOI/risk-cost ranking with weights versioned and tested.
6. Add calibration metrics and held-out evaluation.
7. Integrate RSI paired comparison and persistent artifact identity.
8. Add regression tests for correlation, stale evidence, contradictions, zero-probability outcomes, no-safe-action, budget exhaustion and misleading confidence.
9. Run a blinded held-out evaluation before exposing numeric confidence to users.

**Do not add a neural network, external LLM call or model-weight training path as a shortcut.**
