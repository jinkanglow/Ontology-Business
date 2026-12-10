import json, unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
W=R/'examples/ehailing-v40'
def get(m,k):return json.loads((W/'merged'/f'{m}.json').read_text())[k]
class Consolidation(unittest.TestCase):
 def test_independent_identity(self):
  a={x['id']:x for x in get('m1','aggregates')}; self.assertIn('OBJ-REVERSAL',a); self.assertNotIn('reversalAmount',[x['name'] for x in a['OBJ-PAY']['attributes']]); self.assertIn('originalPaymentId',[x['name'] for x in a['OBJ-REVERSAL']['attributes']]); self.assertTrue(any(x['sourceAggregate']=='OBJ-REVERSAL' and x['targetAggregate']=='OBJ-PAY' for x in get('m1','aggregate_associations')))
 def test_report_consistency(self):
  c={x['name']:x['sourceExpression'] for x in get('m7','query_reports')[0]['resultColumns']}; self.assertEqual(c['netCashAfterReversal'],'SUM(pay.paid) - SUM(rev.amount)'); self.assertIn(c['netCashAfterReversal'],c['cashLessFuel']); self.assertIn(c['netCashAfterReversal'],c['originalUnpaidDifference'])
 def test_history_preserved(self):
  self.assertIn('version: 3.9.0',(R/'legacy/SKILL-v3.9.md').read_text()); self.assertIn('version: 4.0.0',(R/'SKILL.md').read_text())
