import json
from pathlib import Path
import tempfile
import unittest

from scripts.summarize import render_summary


class SummaryTests(unittest.TestCase):
    def test_large_review_list_is_counted_without_expanding_every_rule(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            findings = [{'id': f'broad-{index}', 'rule': f'DOMAIN-KEYWORD,ad-{index}',
                         'reason': 'New pattern, IP or compiled exception rule'} for index in range(767)]
            (root / 'validation.json').write_text(json.dumps({
                'status': 'review-required', 'findings': findings}))
            (root / 'engines.json').write_text(json.dumps({'status': 'passed'}))
            summary = render_summary(root, {})
            self.assertIn('767', summary)
            self.assertIn('内核验证通过，规则变更待审核', summary)
            self.assertIn('VALIDATION.md', summary)
            self.assertNotIn('broad-766', summary)
            self.assertLess(len(summary), 4000)
            self.assertEqual(len(json.loads((root / 'validation.json').read_text())['findings']), 767)

    def test_engine_failure_is_prominent_and_not_reported_as_review_only(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'validation.json').write_text(json.dumps({'status': 'review-required', 'findings': []}))
            reason = 'Mihomo routing evidence missing: ad-request\nprivate runtime details <script>'
            (root / 'engines.json').write_text(json.dumps({'status': 'failed', 'reason': reason}))
            summary = render_summary(root, {'engines': {'outcome': 'failure'}, 'seal': {'outcome': 'skipped'}})
            self.assertIn('构建检查失败，候选发布被阻止', summary)
            self.assertIn('Mihomo routing evidence missing: ad-request', summary)
            self.assertIn('内核匹配 | 失败', summary)
            self.assertNotIn('private runtime details', summary)
            self.assertNotIn('内核验证通过', summary)

    def test_early_failure_does_not_need_validation_artifacts(self):
        with tempfile.TemporaryDirectory() as temporary:
            summary = render_summary(Path(temporary), {'inputs': {'outcome': 'failure'}})
            self.assertIn('规则构建 | 失败', summary)
            self.assertIn('未生成', summary)
            self.assertIn('候选发布被阻止', summary)
