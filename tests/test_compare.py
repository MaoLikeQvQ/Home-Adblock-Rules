import json
from contextlib import nullcontext
from pathlib import Path
import socket
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts.compare_sources import compare, reference
from scripts.validate import digest
from scripts.rules.parsers import parse_classical
from scripts.smoke_engines import adguard_reference_probe, check_adguard


class SourceComparisonTests(unittest.TestCase):
    def candidate(self, root, sources):
        candidate = root / 'candidate'
        (candidate / 'sources/config').mkdir(parents=True)
        (candidate / 'sources/tests').mkdir()
        pins = {name: {'version': 'fixture', 'sha256': '0' * 64}
                for name in ['mihomo', 'adguard']}
        (candidate / 'sources/config/validation.json').write_text(json.dumps({
            'engines': {'fixture': pins}}))
        (candidate / 'sources/tests/scenarios.json').write_text(json.dumps({
            'cases': [{'id': 'ad', 'targets': ['clash', 'adguard']}]}))
        data = b'||project.example.com^\n'
        (candidate / 'adguard.txt').write_bytes(data)
        (candidate / 'report.json').write_text(json.dumps({
            'sources': sources, 'counts': {'adguard_block': 1},
            'output_sha256': {'adguard.txt': digest(data)}}))
        return candidate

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

    def test_reference_metadata_counts_supported_headers_without_changing_rules(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for index, header in enumerate(['[Adblock Plus]', '[Adblock Plus 2.0]', '']):
                with self.subTest(header=header):
                    data = (header + '\n! notice\n||ads.example.com^\n@@|api.example.com^\n').encode()
                    snapshot = root / 'input.txt'
                    snapshot.write_bytes(data)
                    directory = root / str(index)
                    counts = reference({'id': 'fixture', 'format': 'adguard', 'sha256': digest(data)},
                                       snapshot, directory)
                    report = json.loads((directory / 'report.json').read_text())
                    self.assertEqual(counts['adguard_block'], 1)
                    self.assertEqual(counts['adguard_allow'], 1)
                    self.assertEqual(report['adguard_filter_rules_count'], 2 + bool(header))
                    self.assertEqual((directory / 'adguard.txt').read_bytes(), data)

    def test_compare_discovers_new_sources_and_uses_withheld_native_rules(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            native = b'! native snapshot\n||candidate.example.com^\n@@||api.candidate.example.com^\n'
            sources = [
                {'id': 'hagezi-dns', 'format': 'adguard', 'targets': ['clash', 'adguard'],
                 'block_policy': 'reviewed', 'selection': {'selected_blocks': 0},
                 'sha256': digest(native), 'snapshot': 'sources/hagezi-dns.txt'},
                {'id': 'oisd-dns', 'format': 'adguard', 'targets': ['adguard', 'clash'],
                 'sha256': digest(native), 'snapshot': 'sources/oisd-dns.txt'},
                # No snapshot: this native wildcard input must not be converted.
                {'id': 'awa-dns', 'format': 'adguard', 'targets': ['adguard']},
                {'id': 'awa-clash', 'format': 'classical', 'targets': ['clash']},
            ]
            candidate = self.candidate(root, sources)
            for name in ['hagezi-dns', 'oisd-dns']:
                (candidate / 'sources' / (name + '.txt')).write_bytes(native)
            observed = {}

            def check_dns(binary, directory, *args, **kwargs):
                observed[directory.name] = (directory / 'adguard.txt').read_bytes()
                return [{'status': 'passed'}]

            with patch('scripts.compare_sources.platform_id', return_value='fixture'), \
                    patch('scripts.compare_sources.install_engine', return_value=(Path('fixture'), {})), \
                    patch('scripts.compare_sources.check_mihomo', return_value=[{'status': 'passed'}]), \
                    patch('scripts.compare_sources.check_adguard', side_effect=check_dns):
                result = compare(candidate, root / 'cache')
            self.assertEqual(set(result['references']), {'hagezi-dns', 'oisd-dns'})
            self.assertEqual(set(result['variants']), {'project', 'hagezi-dns', 'oisd-dns'})
            self.assertEqual(result['references']['hagezi-dns']['block_policy'], 'reviewed')
            self.assertEqual(result['variants']['hagezi-dns']['counts']['adguard_block'], 1)
            self.assertEqual(result['variants']['hagezi-dns']['counts']['adguard_allow'], 1)
            self.assertEqual(observed['hagezi-dns'], native)
            self.assertEqual(observed['oisd-dns'], native)

    def test_compare_rejects_absent_dual_target_sources_before_installing_engines(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            candidate = self.candidate(root, [
                {'id': 'awa-dns', 'format': 'adguard', 'targets': ['adguard']}])
            with patch('scripts.compare_sources.platform_id', return_value='fixture'), \
                    patch('scripts.compare_sources.install_engine') as install:
                with self.assertRaisesRegex(ValueError, 'source targeting both'):
                    compare(candidate, root / 'cache')
            install.assert_not_called()

    def test_compare_new_source_hash_is_checked_before_installing_engines(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = {'id': 'new-dns', 'format': 'adguard', 'targets': ['clash', 'adguard'],
                      'sha256': '0' * 64, 'snapshot': 'sources/new-dns.txt'}
            candidate = self.candidate(root, [source])
            (candidate / source['snapshot']).write_text('||tampered.example.com^\n')
            with patch('scripts.compare_sources.platform_id', return_value='fixture'), \
                    patch('scripts.compare_sources.install_engine') as install:
                with self.assertRaisesRegex(ValueError, 'reference source hash mismatch: new-dns'):
                    compare(candidate, root / 'cache')
            install.assert_not_called()

    def test_reference_readiness_probe_respects_parent_suffix_and_exact_exceptions(self):
        cases = [
            ('||a.example.com^\n||z.example.net^\n@@||example.com^\n', 'z.example.net'),
            ('|a.example.com^\n||z.example.net^\n@@|a.example.com^\n', 'z.example.net'),
            ('||a.example.com^\n@@|a.example.com^\n', 'probe0.a.example.com'),
            ('||a.example.com^\n@@|a.example.com^\n@@||probe0.a.example.com^\n',
             'probe1.a.example.com'),
            ('|a.example.com^\n@@||example.com^\n', None),
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for rules, expected in cases:
                with self.subTest(rules=rules):
                    (root / 'adguard.txt').write_text(rules)
                    if expected is None:
                        with self.assertRaisesRegex(ValueError, 'unexcepted domain block'):
                            adguard_reference_probe(root)
                    else:
                        self.assertEqual(adguard_reference_probe(root), expected)

    def test_reference_readiness_uses_actual_rule_and_waits_for_matcher(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            candidate = root / 'candidate'
            candidate.mkdir()
            (candidate / 'adguard.txt').write_text('[Adblock Plus]\n||activity.example.com^\n')
            (candidate / 'report.json').write_text(json.dumps({
                'counts': {'adguard_block': 1, 'adguard_allow': 0},
                'adguard_filter_rules_count': 2}))
            runtime = root / 'runtime'
            runtime.mkdir()
            case = {'id': 'ad-request', 'host': 'ad.12306.cn', 'expected': 'block', 'query_types': ['A']}
            incomplete_status = {'filters': [{'rules_count': 1}]}
            status = {'filters': [{'rules_count': 2}]}

            def ready(process, check):
                self.assertFalse(check())  # Count must include the native header.
                self.assertFalse(check())  # Metadata alone is insufficient.
                self.assertTrue(check())

            with patch('scripts.smoke_engines.engine_process', return_value=nullcontext(Mock())), \
                    patch('scripts.smoke_engines.free_port', side_effect=[8080, 5353]), \
                    patch('scripts.smoke_engines.wait_ready', side_effect=ready), \
                    patch('scripts.smoke_engines.get_json', side_effect=[
                        incomplete_status,
                        status, {'reason': 'NotFilteredNotFound'},
                        status, {'reason': 'FilteredBlackList'},
                        {'reason': 'NotFilteredNotFound'}]) as request, \
                    patch('scripts.smoke_engines.dns_query', return_value=socket.inet_aton('192.0.2.123')):
                checks = check_adguard(Path('fixture'), candidate, [case], runtime, 8000, 5300, strict=False)
            probe_urls = [call.args[0] for call in request.call_args_list if 'check_host' in call.args[0]]
            self.assertEqual(probe_urls[:2], [
                'http://127.0.0.1:8080/control/filtering/check_host?name=activity.example.com'] * 2)
            self.assertEqual(checks[0]['status'], 'mismatch')
            self.assertEqual(checks[0]['actual'], 'pass')
