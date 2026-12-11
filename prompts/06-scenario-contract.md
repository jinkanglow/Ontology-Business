# 06-scenario — Stage contract

Write `_parts/m4-00.json` with model SCENARIO, domain and event_scenarios. Specify id, name, description, sourceObjectRef, targetObjectRefs, triggerEventRef and steps. Each step has stepId, stepType and nextSteps. Use BEHAVIOR_CALL, RULE_EVALUATE or EVENT_EMIT with the matching registered reference. Use schema-defined gateway and branch fields. All nextSteps resolve locally; terminal steps have an empty list. Keep the graph acyclic; represent recovery separately where necessary. Distinguish actual execution from proposed review and exception paths.

See `schema/closed-fields.json` for the complete field contract.
