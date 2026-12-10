# Business Risk Propagation

## Applicability
When an incident may affect another domain, trace conditional transmission rather than assuming every dependency causes loss.

## Modeling procedure
Identify hazard, exposure, trigger, dependency, buffer, control, owner and recovery condition. Distinguish realized loss from potential exposure. Follow contractual, resource, financial and information paths; avoid summing overlapping exposures. Record alternative paths and evidence gaps.

## Counterexample
Supplier failure need not delay delivery if substitute inventory covers the shortage. An advance payment is exposure, not necessarily a realized loss.

## Six-view mapping
M1 exposures; M2 controls; M3 triggers; ME incidents; M4 conditional propagation and recovery; M7 exposure and loss measures.

## Qualification
Can each path name a trigger, exposed party, buffer and evidence? Are actual losses separated from scenarios?

Record material decisions and evidence in the existing profile or sidecar. Use only schema-supported fields in model JSON. Do not add IDs outside the skeleton.
