import unittest
from pathlib import Path
try:
    from rdflib import Graph
except ImportError:
    Graph = None
ROOT = Path(__file__).resolve().parents[1]/'examples/semantic'
@unittest.skipIf(Graph is None,'install requirements-semantic.txt')
class SemanticTests(unittest.TestCase):
    def test_search(self):
        g = Graph().parse(ROOT/'catalog.ttl',format='turtle')
        rows = list(g.query((ROOT/'search.rq').read_text()))
        self.assertEqual([str(r[0]) for r in rows],['https://example.org/schemaweave/p1'])
