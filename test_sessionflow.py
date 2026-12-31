import unittest
from sessionflow import Variant,Preference,recommend,aggregate
V=[Variant('form-1',1,'quote','a'),Variant('form-2',2,'quote','a',simplification=True),Variant('form-3',3,'quote','b'),Variant('draft-4',4,'quote','b',qualified=False),Variant('hair-1',1,'hair','h')]
class SessionFlowTests(unittest.TestCase):
 def test_new(self):self.assertEqual(recommend(V,'quote')['variant'],'form-3')
 def test_silo(self):self.assertEqual(recommend(V,'hair')['variant'],'hair-1')
 def test_unknown(self):self.assertEqual(recommend(V,'other')['state'],'HOLD_NO_QUALIFIED_VARIANT')
 def test_current(self):self.assertEqual(recommend(V,'quote',Preference(current='form-1',retain_current=True))['state'],'KEEP_CURRENT')
 def test_function_change(self):self.assertEqual(recommend(V,'quote',Preference(current='form-1',opted_in=True))['state'],'ASK_FUNCTIONAL_CONSENT')
 def test_accepted(self):self.assertEqual(recommend(V,'quote',Preference(current='form-1',opted_in=True,accepted_contract='b'))['variant'],'form-3')
 def test_simpler_explicit(self):self.assertEqual(recommend(V,'quote',Preference(current='form-1',request_simpler=True))['candidate'],'form-2')
 def test_unknown_current(self):self.assertEqual(recommend(V,'quote',Preference(current='bad'))['state'],'HOLD_UNSUPPORTED_OR_UNKNOWN_CURRENT')
 def test_rollback_preference(self):self.assertEqual(recommend(V,'quote',Preference(current='form-1',retain_current=True,opted_in=True))['variant'],'form-1')
 def test_no_authority(self):self.assertFalse(recommend(V,'quote')['authority'])
 def test_duplicate(self):
  with self.assertRaises(ValueError):recommend(V+[V[0]],'quote')
 def test_suppress_small(self):self.assertEqual(aggregate([('a',4,4,0)])[0],{'variant':'a','state':'INSUFFICIENT_SAMPLE'})
 def test_counts(self):self.assertEqual(aggregate([('a',10,7,1)])[0]['completion_rate'],.7)
 def test_invalid(self):
  with self.assertRaises(ValueError):aggregate([('a',3,4,0)])
