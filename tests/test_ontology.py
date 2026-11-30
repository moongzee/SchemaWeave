import unittest
from pathlib import Path
try:
    from rdflib import Graph, Namespace, RDF
    from owlrl import DeductiveClosure, OWLRL_Semantics
    from pyshacl import validate
    AVAILABLE = True
except ImportError:
    AVAILABLE = False
ROOT = Path(__file__).resolve().parents[1]/'examples/ontology'
@unittest.skipUnless(AVAILABLE,'install requirements-ontology.txt')
class OntologyTests(unittest.TestCase):
    def test_inference(self):
        g = Graph().parse(ROOT/'model.ttl',format='turtle')
        ex = Namespace('https://example.org/schemaweave/')
        DeductiveClosure(OWLRL_Semantics).expand(g)
        self.assertIn((ex.p1,RDF.type,ex.Outerwear),g)
        self.assertNotIn((ex.p2,ex.color,ex.black),g)
    def test_shape_violation(self):
        g = Graph().parse(ROOT/'model.ttl',format='turtle')
        shapes = Graph().parse(ROOT/'shapes.ttl',format='turtle')
        conforms, _, _ = validate(g,shacl_graph=shapes,inference='none')
        self.assertFalse(conforms)
