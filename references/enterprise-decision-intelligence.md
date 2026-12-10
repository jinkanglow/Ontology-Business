# Enterprise Decision Intelligence

## Applicability
When a business outcome depends on a choice, separate policy, decision, action and observed consequence.

## Modeling procedure
Identify decision owner, authority, objective, alternatives, information available at decision time, hard constraints and preferences. Record rejected alternatives and trade-offs only when evidenced; distinguish recommendation from actual decision. Define missing-input handling, escalation, effective policy version and feedback. Do not infer optimization objectives from outcomes.

## Counterexample
A credit override may be authorized despite a threshold breach; approval does not prove collection or eliminate exposure.

## Six-view mapping
M1 decision subjects; M2 authorized actions; M3 decision logic; ME decisions and outcomes; M4 escalation; M7 outcome measures.

## Qualification
Can the decision be reconstructed using contemporaneous facts and authority? Are unknown inputs handled explicitly?

Record material decisions and evidence in the existing profile or sidecar. Use only schema-supported fields in model JSON. Do not add IDs outside the skeleton.

## v3.4 — Decision economics qualification
For material decisions distinguish alternatives, actual selection, authorization, execution and realized consequences. Do not invent events or scenarios for unselected alternatives. A narrow analytical model may legitimately leave ME and M4 empty; explain scope and retain release warnings. Compare options on identical product, period, currency and consumption basis. Separate acquisition value, cash timing, stock valuation, period expense and lifetime benefit. State incremental baseline and missing terms. Use actual model IDs and test a counterexample where a lower unit price increases comparable period cost. Do not equate formula tests with general execution or business certification. See examples/procurement-decision-v34/business-review.md.
