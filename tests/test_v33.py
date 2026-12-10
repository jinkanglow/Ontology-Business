import unittest,json
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
class MechanismFidelity(unittest.TestCase):
 def test_actual_paths(self):
  w=ROOT/'examples/manufacturing-v33/yaml'
  def get(n,k):return yaml.safe_load((w/n).read_text())[k]
  rule=next(x for x in get('m3-rule-model.yaml','rules') if x['id']=='RULE-BONUS-BASIS')
  self.assertEqual(rule['inputParams'][0]['sourceField'],'OBJ-MAKE.madeQuantity')
  self.assertIn('BHV-QUERY-FLOW',rule['reusedBy'])
  bhv=next(x for x in get('m2-behavior-model.yaml','behaviors') if x['id']=='BHV-QUERY-FLOW')
  self.assertIn(rule['id'],bhv['appliedRules'])
  qr=get('m7-report-model.yaml','query_reports')[0]
  self.assertEqual(qr['behaviorRef'],bhv['id'])
  cols={x['name']:x['sourceExpression'] for x in qr['resultColumns']}
  self.assertEqual(cols['bonusBasisUnits'],'make.madeQuantity')
  self.assertEqual(cols['shippedUnits'],'ship.shippedQuantity')
  self.assertIn('not payout',qr['metricDefinition'])
 def test_counterexample(self):
  a,b=(100,85),(100,60)
  self.assertEqual(a[0],b[0]);self.assertNotEqual(a[1],b[1])
  self.assertEqual(120-a[1],35);self.assertEqual(120-b[1],60)
