# Business Dynamics Intelligence

## Applicability
When outcomes depend on time, accumulation or feedback, reconstruct the actual state trajectory before choosing model elements.

## Modeling procedure
Identify opening stock, inflows, outflows, adjustments, units, interval and boundary. Separate event time, recording time and effective time. Trace each proposed causal link to a mechanism and evidence; distinguish delay, correlation and causation. Identify feedback only when the return path is supported.

## Counterexample
A growing order backlog may reflect reduced cancellations rather than reduced capacity. A recorded status change may be late.

## Six-view mapping
M1 stocks and identities; M2 transitions; M3 guards; ME dated facts; M4 trajectories; M7 reconciled flows.

## Qualification
Can opening stock plus net flows reproduce closing stock? Which links are observed versus proposed?

Record material decisions and evidence in the existing profile or sidecar. Use only schema-supported fields in model JSON. Do not add IDs outside the skeleton.
