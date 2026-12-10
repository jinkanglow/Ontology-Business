import unittest, tempfile, shutil, subprocess, sys, json
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
class ManufacturingQualification(unittest.TestCase):
 def test_pipeline_and_roundtrip(self):
  with tempfile.TemporaryDirectory() as t:
   w=Path(t)/'case'; shutil.copytree(ROOT/'examples/manufacturing-v32',w)
   def run(cmd,*flags):
    p=subprocess.run([sys.executable,str(ROOT/'scripts/obm.py'),cmd,str(w),*flags],capture_output=True,text=True); self.assertEqual(p.returncode,0,p.stdout+p.stderr)
   for cmd,flags in [('check',()),('merge',('--strict',)),('quality',('--strict',)),('toyaml',()),('render',('--strict',)),('selftest',())]: run(cmd,*flags)
   q=json.loads((w/'quality-report.json').read_text())['summary']; self.assertEqual(q['errors'],0); self.assertEqual(q['scopeReviewStatus'],'PENDING'); self.assertEqual(q['businessQualification'],'NOT_VERIFIED'); self.assertEqual(q['scopeReviewCandidates'],len(q['scopeReviewItems']))
   def snapshot(): return {p.name:yaml.safe_load(p.read_text()) for p in (w/'yaml').glob('*.yaml')}
   before=snapshot(); self.assertEqual(len(before),6); run('fromyaml'); run('merge','--strict'); run('toyaml'); self.assertEqual(before,snapshot())
 def test_quantity_interpretation(self):
  self.assertEqual(100-85,15); self.assertEqual(120-85,35)
  # No capacity inference is warranted from these observed quantities.
  report=yaml.safe_load((ROOT/'examples/manufacturing-v32/yaml/m7-report-model.yaml').read_text())['query_reports'][0]
  self.assertIn('not proven inventory or capacity',report['metricDefinition'])
