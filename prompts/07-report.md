# 07-report

Read `references/business-reality-discovery.md` and the original detailed contract `legacy/07-report-contract.md`. Schema overrides conflicting examples.

Define metric meaning, grain, period, currency, source fields, joins, reconciliation and decision purpose. Exactly one primary source; reportOptions for REPORT.

Return only the stage artifact specified in SKILL.md. For shards use strict JSON, existing skeleton IDs and closed fields. Record unresolved business claims in profile or evidence sidecars; do not fabricate.

## v2.2 reasoning checkpoint
Read the applicable operational-reality and contextual-knowledge references. Define population, units, start/end events, waiting versus processing time and missing data; separate local efficiency from outcome. Keep unsupported fields in the existing profile or evidence sidecar.

## v2.3 mechanism checkpoint
Read `references/economic-reality.md`, `references/business-mechanism.md`. Apply to material decisions only; record evidence, counterexample and affected model IDs in profile or sidecar. Do not change the stage output contract.

## v2.4 decision checkpoint
When material, read `references/value-creation-capture.md`, `references/resource-capacity.md`, `references/business-dynamics.md`. Define units, denominator, time window, stock-flow reconciliation and cost exclusions. Record evidence and unresolved claims in profile or sidecar; preserve stage output contract.

## v2.5 governance checkpoint
Define KPI population, denominator, time, lineage and counter-metrics; distinguish economic outcomes. Use only relevant governance references; do not invent schema fields.


## v2.6 judgment gate
Apply references/modeling-judgment-quality.md to this stage. For cross-domain facts use context-integration and cross-domain-reconciliation; preserve local meaning, evidence and acceptance responsibility. Trace local decisions to enterprise outcomes only with supported dependencies. Keep closed-field JSON and existing IDs; record unsupported or unrepresentable claims in the profile/evidence sidecar. Do not pad the model.


## v2.7 acceptance checkpoint
Verify metric grain, units, period, population and reconciliation; distinguish graph-supported from sidecar-only answers. Record findings in the existing profile/evidence sidecar; preserve stage output contract. Apply only material earlier checkpoints.

### v2.8 output gate
Use registered IDs only. Trace the material business question through actual fields and links; record evidence gaps and test a counterexample. Do not claim a fixture is an independent agent run.

For material reconciliation reports, specify independent source aggregation, common identity, grain, cutoff, units and currency. Test fan-out and missing-source counterexamples. Do not claim executable coverage unless an actual execution result exists; do not infer payable from invoice less cash.


## v3.1 judgment checkpoint
Specify grain, allocation, cutoff and independent aggregation; distinguish local KPI from net enterprise result. Apply the unified SKILL.md protocol; preserve the stage contract.

## v3.3 mechanism fidelity gate
For each material mechanism, distinguish observed fact, measurement basis, policy, actual decision, and causal hypothesis. Trace the basis through actual object fields, rule, behavior and report when applicable. A local incentive metric is not a payout formula or proof of causation. Compare a counterexample with equal local KPI and different enterprise outcome. Do not invent payroll, capacity, events or subscribers to close a gap. Record unsupported conclusions as evidence-blocked; inspect actual merged paths after repair.

## v3.4 — Decision economics qualification
For material decisions distinguish alternatives, actual selection, authorization, execution and realized consequences. Do not invent events or scenarios for unselected alternatives. A narrow analytical model may legitimately leave ME and M4 empty; explain scope and retain release warnings. Compare options on identical product, period, currency and consumption basis. Separate acquisition value, cash timing, stock valuation, period expense and lifetime benefit. State incremental baseline and missing terms. Use actual model IDs and test a counterexample where a lower unit price increases comparable period cost. Do not equate formula tests with general execution or business certification. See examples/procurement-decision-v34/business-review.md.

## v3.5 — Scope-aware quality

Run `python scripts/obm.py quality WORKDIR --release`. The threshold remains 80 with zero errors. `score` and `legacyScore` preserve the original score; `effectiveScore` is the release score. Only low-budget warnings with a declared, digest-bound scope minimum and single-source report warnings with recognized typed arithmetic, reciprocal behavior binding, grain, purpose and metric definition may be adjusted. Other warnings and all errors retain their penalties. The optional `scope-review.json` requires reviewer, scope, evidenceBasis, sourceDigest, mergedDigest and per-collection minima (minimum and reason). See the procurement decision example. A declaration is not authenticated independent review; a stale or invalid declaration blocks release. Do not use zero minima to hide missing required mechanisms. Arithmetic recognition is not execution or business correctness. Business qualification remains NOT_VERIFIED.

## v3.7 — Cross-domain semantic reasoning
For cross-domain reconciliation, identify the economic bearer, original entitlement, adjustment, cash movement and discharge separately. Distinguish contractual allocation from payment routing; missing allocation blocks final entitlement, not original conditional comparisons. Compare alternative allocations with the same observed cash facts. Establish common identity, currency, cutoff and independent source aggregation before joining. Do not treat closure as discharge or contribution as net profit. Record actual model paths and distinguish conceptual expressions from executed queries. See examples/ehailing-v37/business-review.md for a synthetic author-reviewed candidate and unresolved defects. Do not waive quality warnings merely to pass release.

## v3.8 — Lifecycle and responsibility qualification
For each material lifecycle distinguish operational completion, recorded status, contractual acceptance, financial settlement, discharge and dispute status. Do not infer a transition from another lifecycle. Identify obligor, beneficiary, authority, effective time, transfer basis and discharge evidence where supported; distinguish delegation of execution from transfer of obligation. Missing evidence is UNKNOWN, not false or an actual dispute. Compare identical recorded status with different contractual outcomes. Use independent fields only where distinctions matter; create separate aggregates only when identity and lifecycle warrant them. A proposed review workflow is not an observed execution sequence; do not emit invented approval, transfer or discharge events. Trace actual model IDs and state which transitions are evidence-blocked. See examples/ehailing-v38/business-review.md. Preserve 80-point release gate and all unresolved warnings.

## v3.9 — Transaction integrity and exception recovery
For material exceptions, trace original commitment and fact, exception identity, affected party, authority, effective time and recorded time, adjustment linkage, economic effect and remaining obligation. Distinguish cancellation (future performance), correction (record accuracy), reversal (offsetting economic movement), compensation (new remedial performance), and replacement (new execution). Preserve original history; never assume a correction moves cash or a reversal discharges a contract. Reconcile independently aggregated signed movements at a common cutoff; missing completeness is not zero. Compare before/after and same-status/different-outcome counterexamples. Use independent adjustment objects when identity, repeated adjustments or lifecycle matters; otherwise explicitly record limitations in evidence sidecar. A proposed recovery review is not an executed recovery. Do not invent events, authority, chronology or final settlement. Keep the existing release threshold and record material gaps even when engineering checks pass.
