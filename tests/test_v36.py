import unittest,sys,json,tempfile,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import obm
W=ROOT/'examples/procurement-decision-v34'
class Assurance(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.w=Path(self.tmp.name)/'case';shutil.copytree(W,self.w);self.p=self.w/'semantic-review.json';self.review=json.loads(self.p.read_text());self.r=json.loads((self.w/'merged/m7.json').read_text())['query_reports'];self.status={'QR-OPTIONS':'DERIVED_DEFINITION_PRESENT'}
 def run_review(self):return obm.semantic_assurance(str(self.w),self.r,self.status)
 def save(self):self.p.write_text(json.dumps(self.review))
 def test_pass(self):
  r=self.run_review();self.assertEqual(r['status'],'AUTHOR_VECTORS_PASSED');self.assertEqual(len(r['checks']),9)
 def test_wrong_formula(self):
  self.r[0]['resultColumns'][2]['sourceExpression']='opt.quantity * opt.unitPrice';self.assertEqual(self.run_review()['status'],'FAILED')
 def test_evidence_changed(self):
  (self.w/'source.md').write_text('changed');self.assertEqual(self.run_review()['status'],'STALE')
 def test_missing_column(self):
  self.review['vectors'][0]['expected'].pop('acquisitionValue');self.save();self.assertEqual(self.run_review()['status'],'INVALID')
 def test_duplicate(self):
  self.review['vectors'].append(self.review['vectors'][0]);self.save();self.assertEqual(self.run_review()['status'],'INVALID')
 def test_release_blocks_wrong_expected(self):
  self.review['vectors'][0]['expected']['acquisitionValue']=0;self.save();p=subprocess.run([sys.executable,str(ROOT/'scripts/obm.py'),'quality',str(self.w),'--release'],capture_output=True);self.assertNotEqual(p.returncode,0);self.assertEqual(json.loads((self.w/'quality-report.json').read_text())['summary']['effectiveScore'],100)
 def test_unsafe_arithmetic(self):
  for expr in ['__import__("os")','opt.quantity / 0','1e999','opt.unknown']:
   with self.assertRaises((ValueError,ArithmeticError,KeyError)):obm.evaluate_metric(expr,'opt',{'quantity':1})
 def test_absent(self):
  self.p.unlink();self.assertEqual(self.run_review()['status'],'ABSENT')
