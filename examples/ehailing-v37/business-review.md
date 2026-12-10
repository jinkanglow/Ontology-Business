# Cross-domain qualification — author review, synthetic

Source: source.md (v3.1 input only). This is a same-assistant candidate, not a blind or independent agent experiment. Proposed record types, many-to-one links, capture behaviors, event delivery and review workflow are not verified platform architecture. No actual record keys, timestamps or contract terms are supplied.

| Question | Status | Path / result |
|---|---|---|
| Original entitlement | SIDECAR_ONLY | OBJ-TRIP + OBJ-FEE → RULE-ORIGINAL → BHV-RECON → QR-RECON; RM32 conditional on fare minus commission |
| Original unpaid difference | SIDECAR_ONLY | OBJ-PAY → QR-RECON; RM12 before refund adjustment |
| Cash less fuel | SIDECAR_ONLY | OBJ-PAY + OBJ-FUEL → QR-RECON; RM14, not profit |
| Original contribution after fuel | SIDECAR_ONLY | QR-RECON; RM26 before refund, not net profit |
| Final entitlement and outstanding | EVIDENCE_BLOCKED | OBJ-REFUND → RULE-ALLOCATION → BHV-RECON; allocation and commission adjustment terms missing |
| Does app closure discharge liability? | EVIDENCE_BLOCKED | OBJ-TRIP.closed is not proof of discharge |

## Decision ledger
- Separate payment from entitlement: a payment can be partial; a single net amount loses the distinction. Keep original entitlement derived rather than invent a contractual receivable instance. Actual entitlement terms remain unverified.
- Separate refund from allocation: same RM5 refund can be borne by platform or driver. Do not default to either; RULE-ALLOCATION blocks final inference. Allocation record identity and lifecycle are unknown, so do not invent an aggregate or approval event.
- Separate fuel from total expense: RM6 is only fuel. Do not label contribution as net profit.
- Separate service closure from financial closure: completed trip and closed app are supplied, settlement discharge is not.
- Use independent aggregation per source at trip/currency/cutoff grain; actual join keys and completeness are missing. M7 expressions are conceptual, not executable cross-source queries.

## Counterexamples (conditional, not observed)
Assume original commission unchanged, full refund assigned to one party, no other adjustments. Platform bears refund: entitlement 32, unpaid 12, contribution after fuel 26. Driver bears refund: entitlement 27, unpaid 7, contribution 21. Cash less fuel remains 14 in both. Split allocation is possible; unknown allocation must not produce a final value.

## Remaining defects
No verified allocation policy, actual settlement lifecycle, timestamps, join keys, or subscriber evidence. One-step review scenario is proposed and insufficient for end-to-end execution qualification. No scope waiver requested; quality score 74 fails release. Cross-source expressions are not covered by v3.6 single-source assurance. No independent review or browser interaction.
