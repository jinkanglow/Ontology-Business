import unittest,sys,json,tempfile,shutil,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import obm
W=ROOT/'examples/procurement-decision-v34'
class ScopeQuality(unittest.TestCase):
 def setUp(self):
  self.r=json.loads((W/'merged/m7.json').read_text())['query_reports'][0];self.a=json.loads((W/'merged/m1.json').read_text())['aggregates'];self.b=json.loads((W/'merged/m2.json').read_text())['behaviors']
 def test_derived(self): self.assertEqual(obm.report_semantics(self.r,self.a,self.b),'DERIVED_DEFINITION_PRESENT')
 def test_projection(self):
  for c in self.r['resultColumns']:c['sourceExpression']='opt.quantity'
  self.assertEqual(obm.report_semantics(self.r,self.a,self.b),'REVIEW_REQUIRED')
 def test_unknown_field(self):
  for c in self.r['resultColumns']:c['sourceExpression']='opt.fake * opt.quantity'
  self.assertEqual(obm.report_semantics(self.r,self.a,self.b),'REVIEW_REQUIRED')
 def test_missing_grain(self):
  self.r.pop('measurementGrain');self.assertEqual(obm.report_semantics(self.r,self.a,self.b),'REVIEW_REQUIRED')
 def test_scope_stale_and_minimum(self):
  with tempfile.TemporaryDirectory() as t:
   w=Path(t)/'case';shutil.copytree(W,w); counts={'aggregates':1,'behaviors':1,'rules':1,'query_reports':1}
   accepted,status=obm.scope_dispositions(str(w),[],counts);self.assertEqual(status,'DECLARED_REVIEW');self.assertIn('aggregates',accepted)
   counts['aggregates']=0;self.assertNotIn('aggregates',obm.scope_dispositions(str(w),[],counts)[0])
   p=w/'scope-review.json';r=json.loads(p.read_text());r['sourceDigest']='bad';p.write_text(json.dumps(r));self.assertEqual(obm.scope_dispositions(str(w),[],counts),(set(),'STALE'))
 def test_missing_binding(self):
  self.b[0].pop('queryReportRef');self.assertEqual(obm.report_semantics(self.r,self.a,self.b),'REVIEW_REQUIRED')
