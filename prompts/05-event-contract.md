# 05-event — Stage contract

Write `_parts/me-00.json` with model EVENT, domain and events. Use eventId and eventName, not id and name. Specify producerType, producerBehaviorRef, producerEntityRef, payload, ordering and version as required by schema. Payload entries specify name and type and may reference sourceField. Use only schema-defined producer, subscriber and ordering enums. Preserve business occurrence versus recording time and distinguish actual events from proposed events. Do not invent subscribers to improve coverage.

See `schema/closed-fields.json` for the complete field contract.
