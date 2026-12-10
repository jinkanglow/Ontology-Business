import unittest,sys,json,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from semantic_execution import reconcile
class SemanticExecution(unittest.TestCase):
 def setUp(self):
  self.packet=json.loads((ROOT/'examples/semantic-execution/packet.json').read_text()); self.models=ROOT/'examples/procure-to-pay-v29/yaml'
 def test_fanout(self):
  r=reconcile(self.models,self.packet);self.assertEqual(r['metrics'],dict(undelivered='40',inspectionDifference='0',invoiceLessCash='500'));self.assertIsNone(r['contractualLiability'])
 def test_duplicate(self):
  self.packet['rows'].append(copy.deepcopy(self.packet['rows'][1]));self.assertRaises(ValueError,reconcile,self.models,self.packet)
 def test_wrong_link(self):
  self.packet['rows'][1]['commitmentId']='PO2';self.assertRaises(ValueError,reconcile,self.models,self.packet)
 def test_missing(self):
  self.packet['rows']=[r for r in self.packet['rows'] if r['objectRef']!='OBJ-PAYMENT'];self.assertRaises(ValueError,reconcile,self.models,self.packet)
 def test_currency(self):
  self.packet['currency']='USD';self.assertRaises(ValueError,reconcile,self.models,self.packet)
 def test_incomplete(self):
  self.packet['completeSnapshot']=False;self.assertRaises(ValueError,reconcile,self.models,self.packet)
