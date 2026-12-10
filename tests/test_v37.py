import unittest,json
from pathlib import Path
from decimal import Decimal as D
W=Path(__file__).resolve().parents[1]/'examples/ehailing-v37'
class CrossDomain(unittest.TestCase):
 def test_actual_paths(self):
  def load(m,k): return json.loads((W/'merged'/f'{m}.json').read_text())[k]
  b=next(x for x in load('m2','behaviors') if x['id']=='BHV-RECON'); r=load('m7','query_reports')[0]
  self.assertEqual(b['queryReportRef'],r['id']); self.assertEqual(r['behaviorRef'],b['id'])
  self.assertIn('RULE-ALLOCATION',b['appliedRules']); self.assertEqual(len(r['sourceObjects']),5)
  self.assertEqual({x['name'] for x in r['resultColumns']},{'originalEntitlement','originalUnpaidDifference','cashLessFuel','originalContributionAfterFuel','refundAmount'})
 def test_conditional_counterexample(self):
  fare,fee,paid,refund,fuel=map(D,['40','8','20','5','6'])
  original=fare-fee
  self.assertEqual((original,original-paid,paid-fuel,original-fuel),(D(32),D(12),D(14),D(26)))
  self.assertEqual((original-refund,original-refund-paid,original-refund-fuel),(D(27),D(7),D(21)))
 def test_unknown_not_final_metric(self):
  r=json.loads((W/'merged/m7.json').read_text())['query_reports'][0]
  self.assertNotIn('finalEntitlement',[x['name'] for x in r['resultColumns']]); self.assertIn('unknown',r['metricDefinition'].lower())
