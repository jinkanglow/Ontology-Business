import json, unittest
from pathlib import Path
W=Path(__file__).resolve().parents[1]/"examples/ehailing-v38"
def get(m,k): return json.loads((W/"merged"/f"{m}.json").read_text())[k]
class Lifecycle(unittest.TestCase):
 def test_independent_fields(self):
  a=get("m1","aggregates")[0]; self.assertTrue({"closed","serviceCompleted"} <= {x["name"] for x in a["attributes"]})
 def test_discharge_path(self):
  r=next(x for x in get("m3","rules") if x["id"]=="RULE-DISCHARGE"); b=next(x for x in get("m2","behaviors") if x["id"]=="BHV-RECON"); self.assertIn(r["id"],b["appliedRules"]); self.assertIn(b["id"],r["reusedBy"]); self.assertIn("unknown",r["unknownInputHandling"])
 def test_review_not_discharge(self):
  s=get("m4","event_scenarios")[0]; self.assertEqual([x["stepType"] for x in s["steps"]],["RULE_EVALUATE","RULE_EVALUATE","BEHAVIOR_CALL"]); self.assertIn("not settlement completion",s["acceptanceCriteria"]); self.assertFalse(any("DISCHARGE" in x["eventId"] for x in get("me","events")))
 def test_no_final_claim(self):
  r=get("m7","query_reports")[0]; self.assertIn("dispute status unknown",r["metricDefinition"]); self.assertNotIn("finalEntitlement",[x["name"] for x in r["resultColumns"]])
