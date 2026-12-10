import unittest, tempfile, shutil, subprocess, sys, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ProductionTests(unittest.TestCase):
 def test_integrity_and_gate(self):
  with tempfile.TemporaryDirectory() as t:
   w=Path(t)/'case'; shutil.copytree(ROOT/'examples/procure-to-pay-v29',w)
   def run(c,*args): return subprocess.run([sys.executable,str(ROOT/'scripts/obm.py'),c,str(w),*args],capture_output=True).returncode
   self.assertEqual(run('merge','--strict'),0)
   self.assertEqual(run('quality','--strict'),0)
   self.assertNotEqual(run('quality','--release'),0)
   self.assertEqual(run('toyaml'),0)
   f=w/'merged/m1.json'; f.write_text(f.read_text()+' ')
   self.assertNotEqual(run('toyaml'),0)
   self.assertNotEqual(run('quality'),0)
   self.assertEqual(run('merge','--strict'),0)
   self.assertEqual(run('toyaml'),0)
   (w/'merged/m7.json').unlink()
   self.assertNotEqual(run('toyaml'),0)
