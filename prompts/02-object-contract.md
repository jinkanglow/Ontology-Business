# 02-object — Stage contract

Write `_parts/m1-00.json` with model OBJECT, domain, aggregates, aggregate_associations and data_dictionaries. Use only registered OBJECT IDs. Each aggregate has id, name, alias, description, aggregateType AGGREGATE_ROOT and attributes. Use schema-defined types, including AggregateRootRef with targetAggregate, DictionaryRef with dictionaryRef, Enum with enumValues. Include entities, valueObjects, lifecycle and invariants only when justified. Associations must connect existing aggregates and use schema-defined cardinality. Split large shards without duplicating IDs. Model identity, context and responsibility rather than database tables.

See `schema/closed-fields.json` for the complete field contract.
