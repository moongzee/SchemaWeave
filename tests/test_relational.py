import sqlite3
import unittest
from pathlib import Path
class RelationalTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.executescript((Path(__file__).resolve().parents[1]/'examples/relational/schema.sql').read_text())
        self.addCleanup(self.db.close)
    def test_repeated_purchase(self):
        self.assertEqual(self.db.execute('SELECT SUM(quantity*unit_price_minor) FROM order_line WHERE currency=?', ('KRW',)).fetchone()[0],260000)
    def test_orphan(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO order_line VALUES(1,2,99,1,1,'KRW')")
    def test_quantity(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO order_line VALUES(1,2,1,0,1,'KRW')")
    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO order_line VALUES(1,1,1,1,1,'KRW')")
