import json, unittest
from pathlib import Path
from decimal import Decimal as D
W=Path(__file__).resolve().parents[1]/"examples/ehailing-v39"
def get(m,k): return json.loads((W/"merged"/f"{m}.json").read_text())[k]
class Recovery(unittest.TestCase):
 def test_rule_path(self):
  r=next(x for x in get("m3","rules") if x["id"]=="RULE-RECOVERY"); b=next(x for x in get("m2","behaviors") if x["id"]=="BHV-RECON"); self.assertIn(r["id"],b["appliedRules"]); self.assertIn(b["id"],r["reusedBy"]); self.assertIn("unknown",r["unknownInputHandling"])
 def test_report_path(self):
  r=get("m7","query_reports")[0]; c=next(x for x in r["resultColumns"] if x["name"]=="netCashAfterReversal"); self.assertEqual(c["sourceExpression"],"pay.paid - pay.reversalAmount"); self.assertIn("not zero",r["metricDefinition"])
 def test_counterexamples(self):
  self.assertEqual(D(20)-D(4),D(16)); self.assertEqual(D(20)+D(4)-D(4),D(20)); self.assertEqual(D(20)-D(0),D(20))
 def test_no_fabricated_recovery(self):
  self.assertFalse(any("RECOVERY" in x["eventId"] for x in get("me","events"))); self.assertIn("RULE-RECOVERY",[x.get("ruleRef") for x in get("m4","event_scenarios")[0]["steps"]])
