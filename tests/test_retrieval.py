import unittest
from scripts.retrieval import reciprocal_rank_fusion, eligible
class RetrievalTests(unittest.TestCase):
    def test_fusion(self):
        self.assertEqual(reciprocal_rank_fusion([['a','b'],['b','c']])[0],'b')
    def test_duplicate(self):
        self.assertEqual(reciprocal_rank_fusion([['a','b','b'],['a']])[0],'a')
    def test_unknown(self):
        self.assertFalse(eligible({'color':None},{'color':'black'}))
        self.assertTrue(eligible({'color':'black'},{'color':'black'}))
