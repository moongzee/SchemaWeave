import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from scripts.validate import validate
class TestPackage(unittest.TestCase):
    def test_package(self):
        self.assertEqual(validate(), [])
    def test_invalid(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'SKILL.md').write_text('bad references/missing.md')
            self.assertEqual(len(validate(root)), 2)
