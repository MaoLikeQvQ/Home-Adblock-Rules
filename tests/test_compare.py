import json
from pathlib import Path
import tempfile
import unittest

from scripts.compare_sources import reference
from scripts.validate import digest
from scripts.rules.parsers import parse_classical


class SourceComparisonTests(unittest.TestCase):
    def test_reference_uses_original_dns_bytes_without_project_protection(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = b'! original notice\n||example.com^\n@@||api.example.com^\n'
            snapshot = root / 'input.txt'
            snapshot.write_bytes(data)
            source = {'id': 'fixture', 'format': 'adguard', 'sha256': digest(data)}
            counts = reference(source, snapshot, root / 'reference')
            self.assertEqual((root / 'reference/adguard.txt').read_bytes(), data)
            self.assertEqual(counts['clash_block'], 1)
            rules = parse_classical((root / 'reference/clash.yaml').read_text(), compiled=True)
            self.assertTrue(next(iter(rules)).startswith('AND,((DOMAIN-SUFFIX,example.com)'))
            self.assertEqual(json.loads((root / 'reference/report.json').read_text())['counts'], counts)

    def test_reference_hash_mismatch_does_not_create_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            snapshot = root / 'input.txt'
            snapshot.write_text('||example.com^\n')
            with self.assertRaisesRegex(ValueError, 'hash mismatch'):
                reference({'id': 'fixture', 'format': 'adguard', 'sha256': '0' * 64}, snapshot, root / 'reference')
            self.assertFalse((root / 'reference').exists())
