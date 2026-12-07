import sqlite3
import unittest
from pathlib import Path

class NormalizationTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript((Path(__file__).resolve().parents[1]/'examples/relational/normalization.sql').read_text(encoding='utf-8'))

    def test_reconstruction(self):
        raw = self.db.execute('SELECT * FROM raw_request ORDER BY request_id,asset_id').fetchall()
        restored = self.db.execute('SELECT * FROM reconstructed_request ORDER BY request_id,asset_id').fetchall()
        self.assertEqual(raw, restored)

    def test_independent_asset(self):
        self.db.execute("INSERT INTO asset VALUES('A3','Mouse')")
        self.assertEqual(self.db.execute("SELECT asset_name FROM asset WHERE asset_id='A3'").fetchone(),('Mouse',))

    def test_delete_preserves_asset(self):
        self.db.execute("DELETE FROM request_line WHERE asset_id='A2'")
        self.assertEqual(self.db.execute("SELECT asset_name FROM asset WHERE asset_id='A2'").fetchone(),('Keyboard',))

    def test_update_consistency(self):
        self.db.execute("UPDATE requester SET requester_name='Sam' WHERE requester_id='U1'")
        self.assertEqual(self.db.execute('SELECT DISTINCT requester_name FROM reconstructed_request').fetchall(),[('Sam',)])

    def test_fk(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO request_line VALUES('R1','missing',1)")

    def test_quantity(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO request_line VALUES('R2','A2',0)")
