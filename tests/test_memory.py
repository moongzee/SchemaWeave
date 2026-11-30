import unittest
from datetime import datetime, timezone
from scripts.memory import Assertion, resolve
def day(n):
    return datetime(2026,1,n,tzinfo=timezone.utc)
def assertion(value,n,**kw):
    return Assertion('u','color',value,'work',day(n),day(n),**kw)
class MemoryTests(unittest.TestCase):
    def test_correction(self):
        self.assertEqual(resolve([assertion('black',1),assertion('blue',2)],'u','color','work',day(3)),('KNOWN','blue'))
    def test_scope(self):
        self.assertEqual(resolve([assertion('black',1)],'u','color','weekend',day(3)),('UNKNOWN',None))
    def test_revoked(self):
        self.assertEqual(resolve([assertion('black',1),assertion('black',2,revoked=True)],'u','color','work',day(3)),('UNKNOWN',None))
    def test_expired(self):
        self.assertEqual(resolve([assertion('black',1,valid_to=day(2))],'u','color','work',day(3)),('UNKNOWN',None))
    def test_future(self):
        self.assertEqual(resolve([assertion('black',3)],'u','color','work',day(2)),('UNKNOWN',None))
    def test_conflict(self):
        self.assertEqual(resolve([assertion('black',1),assertion('blue',1)],'u','color','work',day(2)),('UNKNOWN',None))
