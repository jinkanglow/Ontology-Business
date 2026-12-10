# Manufacturing v3.3 — mechanism repair (author review)
Source: source.md, unchanged synthetic packet. The v3.2 fixture omitted the explicit production bonus basis. The candidate adds RULE-BONUS-BASIS, links it to BHV-QUERY-FLOW and exposes made and shipped units in QR-FLOW. This is a measurement basis, not a payroll formula or causal claim.

| Question | Model path | Result | Qualification |
|---|---|---|---|
| Local bonus basis | OBJ-MAKE.madeQuantity → RULE-BONUS-BASIS → BHV-QUERY-FLOW → QR-FLOW.bonusBasisUnits | 100 units | Conceptual; arithmetic separately checked |
| Shipment outcome | OBJ-SHIP.shippedQuantity → QR-FLOW.shippedUnits | 85 units | Conceptual |
| Production less acceptance | QR-FLOW.productionLessAcceptance | 15 units | Not verified WIP |
| Demand less shipment | QR-FLOW.unshippedDemand | 35 units | Not necessarily overdue orders |
| Bonus payout, causal effect, capacity | source lacks rate, eligibility, counterfactual and capacity evidence | Unknown | EVIDENCE_BLOCKED |

Alternative rejected: model a payroll aggregate or payment event without evidence of actual payout. The same production volume can coexist with different shipment volumes; a local metric cannot substitute for enterprise fulfillment. No independent agent or reviewer; no executable generic query.
