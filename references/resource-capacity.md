# Resource and Capacity Intelligence

## Applicability
When work competes for finite resources, model feasible output rather than nominal process steps.

## Modeling procedure
Identify resource pools, calendars, product mix, service times, reservations, availability, yield, rework and shared constraints. Normalize units. For a simple serial chain with no buffers or losses use the minimum effective stage rate as a bound, not a universal throughput prediction. Separate demand limitation from resource bottlenecks. Trace queue formation and release.

## Counterexample
Adding machines upstream may increase work in progress without increasing shipments; existing finished stock can temporarily decouple shipments from production.

## Six-view mapping
M1 resource pools and work items; M2 allocate/release; M3 capacity constraints; ME consumption; M4 queues; M7 throughput and utilization.

## Qualification
Which resource binds under stated conditions? What evidence would falsify the bottleneck diagnosis?

Record material decisions and evidence in the existing profile or sidecar. Use only schema-supported fields in model JSON. Do not add IDs outside the skeleton.
