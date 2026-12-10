# Decision qualification (synthetic, author-reviewed)

A and B are alternatives, not two executed transactions. The source does not identify a decision maker, approval, actual payment or selection. Empty ME and M4 are intentional; no observed event or workflow is supported. M1 uses one option type with two instance rows, not two aggregate types.

| Measure | A | B | Difference B-A |
|---|---:|---:|---:|
| Unit price | 10 | 9 | -1 |
| Acquisition value | 1000 | 1800 | 800 |
| Closing stock at cost (conditional) | 0 | 900 | 900 |
| Comparable period cost | 1000 | 1020 | 20 |

RM; assumes common product, no opening stock or other movements, consumption valued at option price, and A as zero incremental expense baseline. Actual cash payment, accounting recognition, future demand, lifetime benefit, authority and selected option remain unknown. Upfront payment would increase cash outlay by RM800. The lower unit price alone cannot establish enterprise benefit.

Trace: OBJ-OPTION -> RULE-COST -> BHV-EVALUATE -> QR-OPTIONS. Conceptual report definitions are present; the tests evaluate the stated formulas on synthetic inputs, not a general query engine. No independent reviewer or agent comparison.

Scope review: seven budget warnings are expected for this narrow analytical question; single-source report warning overlooks derived columns. These are reviewer candidates, not approved waivers. Release gate unchanged.
