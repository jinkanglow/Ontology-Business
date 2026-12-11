# 03-behavior — Stage contract

Write `_parts/m2-00.json` with model BEHAVIOR, domain and behaviors. Each behavior has id, name, ownerEntity, behaviorType, triggerType and operationSteps (numbered multiline string). Use COMMAND, QUERY or EVENT_HANDLER; trigger USER_ACTION, EVENT, SYSTEM or EXTERNAL. QUERY must not change state. Use business verbs. Resolve appliedRules, producedEvents and queryReportRef against registered IDs; synchronize reverse links. Record authority and business outcomes only when supported.

See `schema/closed-fields.json` for the complete field contract.
