import unittest, yaml
from pathlib import Path
from decimal import Decimal as D
ROOT=Path(__file__).resolve().parents[1]
class DecisionEconomics(unittest.TestCase):
 def test_economic_counterexample(self):
  def metrics(q,p,c,s,f):return q*p,(q-c)*p,c*p+s+f
  a=metrics(100,D(10),100,0,0); b=metrics(200,D(9),100,80,40)
  self.assertEqual(a,(1000,0,1000));self.assertEqual(b,(1800,900,1020));self.assertEqual(b[2]-a[2],20)
 def test_model_paths_and_no_fabricated_events(self):
  w=ROOT/'examples/procurement-decision-v34/yaml'
  def load(n,k):return yaml.safe_load((w/n).read_text())[k]
  obj=load('m1-object-model.yaml','aggregates')[0]; rule=load('m3-rule-model.yaml','rules')[0]; bhv=load('m2-behavior-model.yaml','behaviors')[0]; qr=load('m7-report-model.yaml','query_reports')[0]
  self.assertEqual(bhv['ownerEntity'],obj['id']);self.assertIn(rule['id'],bhv['appliedRules']);self.assertEqual(qr['behaviorRef'],bhv['id']);self.assertEqual(qr['sourceObjects'][0]['objectRef'],obj['id']);self.assertEqual(load('me-event-model.yaml','events'),[]);self.assertEqual(load('m4-scenario-model.yaml','event_scenarios'),[])
  self.assertEqual({x['name']:x['sourceExpression'] for x in qr['resultColumns']}['comparablePeriodCost'],'opt.consumed * opt.unitPrice + opt.storageExpense + opt.financingExpense')
