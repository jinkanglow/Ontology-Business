---
name: ontology-business-map
description: Discover, build, audit or evolve evidence-aware six-view business ontology models and offline interactive graphs.
version: 4.0.0
allowed-tools: Read,Write,Bash,Glob,Grep
---
# Ontology Business Map

Business reality before technical representation. Modeling judgment before automation. Preserve original IDs, fields, commands and six outputs. Use evidence before assumptions; distinguish observed facts, policy, inference, proposal and unknown. Never equate structural validity with verified business reality.

## Invocation
Input industry and business domain, optional documents and existing models. Modes: DISCOVER (profile only), BUILD (all stages), AUDIT (diagnose without changing files), EVOLVE (additive changes with impact review). Default BUILD. English output unless requested otherwise. Ask only material questions; otherwise proceed with explicit provisional assumptions.

## Active workflow
1. DISCOVER: run init; read evidence and business-reality-discovery, then strategic-domain-intelligence and modeling-judgment-quality. Define scope, exclusions, competency questions, evidence gaps and one normal/exception case in profile.md. AUDIT is read-only; EVOLVE preserves historical IDs and meanings and records migration impact.
2. Freeze skeleton only after material identity, context, responsibility, lifecycle and economic distinctions are decided. Compare alternatives where a distinction is at risk. Record evidence, rejected representation, counterexample and affected IDs in the existing sidecar. No invented IDs or fields.
3. Generate strict JSON in _parts for M1/M2/M3/ME/M4/M7 using the nine English prompts and detailed legacy contracts. Schema is the sole field authority. YAML only via toyaml.
4. Run check --json, merge --strict, quality --strict and quality --release. Require zero errors and effective score >=80. Review each warning; no padding or blanket waivers. Scope and semantic reviews are optional for historical compatibility, but supplied invalid/stale/failed reviews block release. See legacy/SKILL-v3.9.md sections v3.5–v3.6 for exact review contracts.
5. Repair targeted JSON pointers (at most ten issues per iteration); rerun gates. Never hand-edit YAML. If release fails, label outputs diagnostic previews, not qualified releases.
6. Run toyaml, render --strict, selftest. Deliver six YAMLs, offline HTML, graph JSON, reports and business review. Smoke tests are not browser tests. For imported YAML use init then fromyaml --yaml-dir ABSOLUTE_PATH; compare round-trip semantics.

## Selective knowledge routing
Read only relevant lenses; the stage prompts and archived v3.9 entry retain detailed routing. Process: operational-reality, transaction-responsibility, commitment-lifecycle. Identity and semantics: contextual-knowledge, context-integration, semantic-decision-intelligence. Economics: business-mechanism, economic-reality, value-creation-capture, cross-domain-reconciliation, local-global-optimization. Decisions and constraints: enterprise-decision-intelligence, resource-capacity, business-dynamics, risk-propagation. Governance: control-intelligence, organizational-intelligence, governance-intelligence, incentive-agency, control-assurance, institutional-reality, performance-intelligence. Change: business-model-evolution. Use knowledge-application and counterexample-modeling when material. Read empirical-qualification before delivery.

## Material judgment gates
- Separate prescribed, observed, recorded, inferred, proposed, disputed and unknown claims. Do not infer authority, intent, causation or control effectiveness from status or KPI.
- Distinguish operational completion, contractual acceptance, financial settlement, discharge and dispute. Delegation is not transfer of obligation. Missing evidence is not false or zero.
- Preserve original transaction identity. Distinguish correction, cancellation, reversal, compensation and replacement. Repeated adjustments need independent identity and linkage; retain occurrence, recorded and effective time when supported. Do not fabricate chronology or events. Review completion is not recovery.
- Quantitative reports require common grain, currency, unit, cutoff, linkage, allocation and completeness. Independently aggregate one-to-many sources. Distinguish gross movements, net cash, entitlement, liability and profit. Compare alternatives on matching horizon and baseline; no invented execution for unselected options.
- Trace each material question through actual merged IDs; classify MODEL_SUPPORTED, SIDECAR_ONLY, EVIDENCE_BLOCKED or MISSING. Distinguish conceptual definition, execution, instance evidence and independent review. Repair missing material distinctions or disclose them.

## Qualification and CLI
Report structural validity, semantic checks, business review and evidence verification separately. A score is not business truth. Use paired runs with identical model, evidence, tools and budget, answer keys withheld, blind review and critical-error blocking before claiming improvement. Author fixtures and deterministic tests are not independent generation. Python >=3.8, PyYAML; nine original CLI commands retained. Full operational details in legacy/SKILL.md and legacy/SKILL-v3.9.md; schema/closed-fields.json wins over examples. Historical references remain available; active workflow takes precedence over repetitive checkpoints.
