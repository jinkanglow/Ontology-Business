# 05-event

Read `references/transaction-responsibility.md` and the original detailed contract `legacy/05-event-contract.md`. Schema overrides conflicting examples.

Use eventId/eventName, past-tense fact, producer, payload, subscribers and ordering from schema. Distinguish occurrence from notification and evidence.

Return only the stage artifact specified in SKILL.md. For shards use strict JSON, existing skeleton IDs and closed fields. Record unresolved business claims in profile or evidence sidecars; do not fabricate.

## v2.2 reasoning checkpoint
Read the applicable operational-reality and contextual-knowledge references. Separate occurrence, recording, correction and evidence; do not infer business completion from technical notifications. Keep unsupported fields in the existing profile or evidence sidecar.

## v2.3 mechanism checkpoint
Read `references/commitment-lifecycle.md`, `references/cross-domain-reasoning.md`. Apply to material decisions only; record evidence, counterexample and affected model IDs in profile or sidecar. Do not change the stage output contract.

## v2.4 decision checkpoint
When material, read `references/business-dynamics.md`, `references/risk-propagation.md`. Distinguish occurrence, effective and recording times; separate causal evidence from temporal order. Record evidence and unresolved claims in profile or sidecar; preserve stage output contract.

## v2.5 governance checkpoint
Distinguish action occurrence, recording, approval evidence and later correction. Use only relevant governance references; do not invent schema fields.


## v2.6 judgment gate
Apply references/modeling-judgment-quality.md to this stage. For cross-domain facts use context-integration and cross-domain-reconciliation; preserve local meaning, evidence and acceptance responsibility. Trace local decisions to enterprise outcomes only with supported dependencies. Keep closed-field JSON and existing IDs; record unsupported or unrepresentable claims in the profile/evidence sidecar. Do not pad the model.


## v2.7 acceptance checkpoint
Distinguish occurrence, recording and effective time; avoid invented causality. Record findings in the existing profile/evidence sidecar; preserve stage output contract. Apply only material earlier checkpoints.

### v2.8 output gate
Use registered IDs only. Trace the material business question through actual fields and links; record evidence gaps and test a counterexample. Do not claim a fixture is an independent agent run.


## v3.1 judgment checkpoint
Separate occurrence, recording and effective time; preserve reversals and corrections. Apply the unified SKILL.md protocol; preserve the stage contract.

## v3.8 — Lifecycle and responsibility qualification
For each material lifecycle distinguish operational completion, recorded status, contractual acceptance, financial settlement, discharge and dispute status. Do not infer a transition from another lifecycle. Identify obligor, beneficiary, authority, effective time, transfer basis and discharge evidence where supported; distinguish delegation of execution from transfer of obligation. Missing evidence is UNKNOWN, not false or an actual dispute. Compare identical recorded status with different contractual outcomes. Use independent fields only where distinctions matter; create separate aggregates only when identity and lifecycle warrant them. A proposed review workflow is not an observed execution sequence; do not emit invented approval, transfer or discharge events. Trace actual model IDs and state which transitions are evidence-blocked. See examples/ehailing-v38/business-review.md. Preserve 80-point release gate and all unresolved warnings.

## v3.9 — Transaction integrity and exception recovery
For material exceptions, trace original commitment and fact, exception identity, affected party, authority, effective time and recorded time, adjustment linkage, economic effect and remaining obligation. Distinguish cancellation (future performance), correction (record accuracy), reversal (offsetting economic movement), compensation (new remedial performance), and replacement (new execution). Preserve original history; never assume a correction moves cash or a reversal discharges a contract. Reconcile independently aggregated signed movements at a common cutoff; missing completeness is not zero. Compare before/after and same-status/different-outcome counterexamples. Use independent adjustment objects when identity, repeated adjustments or lifecycle matters; otherwise explicitly record limitations in evidence sidecar. A proposed recovery review is not an executed recovery. Do not invent events, authority, chronology or final settlement. Keep the existing release threshold and record material gaps even when engineering checks pass.
