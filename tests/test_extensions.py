import importlib.util, pathlib, unittest
p=pathlib.Path(__file__).resolve().parents[1]/'scripts/obm.py'
s=importlib.util.spec_from_file_location('obm',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class Extensions(unittest.TestCase):
 def check_item(self, **extra):
  item=dict(id='BHV-TEST',name='Approve',ownerEntity='OBJ-ORDER',behaviorType='COMMAND',triggerType='USER_ACTION',operationSteps='Approve order',**extra)
  r=m.Issues(); m.check_collection('BEHAVIOR','behaviors',m.MODELS['BEHAVIOR']['collections']['behaviors'],[item],r,'test',{'OBJ-ORDER','OBJ-ROLE'},{}); return {x['code'] for x in r.errors}
 def test_valid(self): self.assertNotIn('EXT_REF',self.check_item(actorRoleRef='OBJ-ROLE'))
 def test_missing(self): self.assertIn('EXT_REF',self.check_item(actorRoleRef='OBJ-MISSING'))
 def test_type(self): self.assertIn('EXT_TYPE',self.check_item(businessOutcome=42))
 def test_legacy(self): self.assertFalse({'EXT_REF','EXT_TYPE'} & self.check_item())
 def test_serialization(self): self.assertEqual(m.order_dict({'businessOutcome':'accepted'},m.MODELS['BEHAVIOR']['collections']['behaviors']['allowed']),{'businessOutcome':'accepted'})
if __name__=='__main__': unittest.main()
