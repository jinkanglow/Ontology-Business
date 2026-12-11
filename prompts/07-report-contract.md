# 07-report — Stage contract

Write `_parts/m7-00.json` with model REPORT, domain and query_reports. Specify id, name, alias, objectType, description, behaviorRef, sourceObjects, resultColumns and version. Bind to a QUERY behavior. Exactly one primary source; aliases unique. Joins use declared aliases and schema-defined join types. Result columns specify name, label, dataType, sourceExpression and aggregateFunction as required by schema. Define grain, currency, cutoff, completeness and decision purpose. Aggregate independent one-to-many sources before joining. Do not confuse conceptual formulas with executable queries.

See `schema/closed-fields.json` for the complete field contract.
