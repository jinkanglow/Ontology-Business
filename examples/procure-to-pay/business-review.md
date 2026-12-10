# Synthetic fixture review — not qualified for delivery
Source: benchmarks/v2.7/inputs/procure-to-pay.md. Manually authored model fixture; not an independent Skill run.

| Question | Evidence answer | Model path | Status |
|---|---|---|---|
| Ordered / received | 100 / 60 | OBJ-PO.orderedQuantity; OBJ-RECEIPT.receivedQuantity | SIDECAR_ONLY for instance values |
| Accepted / rejected | 50 / 10 | OBJ-INSPECTION.acceptedQuantity / rejectedQuantity | SIDECAR_ONLY for instance values |
| Undelivered | 40 | Separate objects, no reconciliation report | MISSING |
| Invoice / paid | RM1000 / RM500 | OBJ-INVOICE.invoiceAmount; OBJ-PAYMENT.cashAmount | SIDECAR_ONLY for instance values |
| Remaining liability | Unknown | Contract terms absent | EVIDENCE_BLOCKED |
| Closure proves fulfillment? | No | OBJ-PO.recordedStatus; separate receipt and inspection | SIDECAR_ONLY for instance values |

Quality 52/100, below 80. Structural render passed; no browser interaction or independent review. Scenario order, rules, delivery semantics and association cardinalities are proposed, not verified company facts. No claim of model effectiveness improvement.
