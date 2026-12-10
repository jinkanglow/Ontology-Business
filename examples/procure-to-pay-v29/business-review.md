# Candidate review — not qualified for production
Manually authored synthetic candidate, not independent Skill generation. Source: benchmarks/v2.7/inputs/procure-to-pay.md.

QR-RECON and BHV-QUERY-RECON now define a conceptual reconciliation at purchase commitment grain. ASSOC-RECEIPT, ASSOC-INSPECTION, ASSOC-INVOICE and ASSOC-PAYMENT are proposed links; no instance join keys or executable query are supplied.

| Question | Source-derived answer | Status |
|---|---|---|
| Undelivered | 100 - 60 = 40 units | SIDECAR_ONLY; conceptual report added |
| Inspection difference | 60 - 50 - 10 = 0 units | SIDECAR_ONLY; conceptual report added |
| Invoice less cash | RM1000 - RM500 = RM500 | SIDECAR_ONLY; conceptual report added |
| Remaining contractual liability | Unknown | EVIDENCE_BLOCKED |
| ERP closure proves fulfillment | No | SIDECAR_ONLY |

Do not join raw one-to-many sources: two receipts and two payments can multiply rows. Independently aggregate at common grain and cutoff. Missing or ambiguous linkage must block the calculation. No executable query or actual instance data is provided. Legacy score remains 52; release gate fails. Scope candidates require individual review, not automatic waiver.
