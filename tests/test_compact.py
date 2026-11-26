import unittest

from scripts.rules.allowlist import compile_allowlist
from scripts.rules.compact import compact_domains
from scripts.rules.protection import RuleIndex


class DomainCompactionTests(unittest.TestCase):
    def test_only_existing_suffixes_cover_rules_at_label_boundaries(self):
        rules = {'DOMAIN-SUFFIX,ads.example.com', 'DOMAIN,ads.example.com',
                 'DOMAIN-SUFFIX,child.ads.example.com', 'DOMAIN,deep.child.ads.example.com',
                 'DOMAIN,notads.example.com', 'DOMAIN,example.com', 'DOMAIN,ads.example.net',
                 'DOMAIN-KEYWORD,ads', 'IP-CIDR,192.0.2.0/24,no-resolve'}
        kept, decisions = compact_domains(rules)
        self.assertEqual(kept, rules - {'DOMAIN,ads.example.com', 'DOMAIN-SUFFIX,child.ads.example.com',
                                     'DOMAIN,deep.child.ads.example.com'})
        self.assertTrue(all(item['covered_by'] == 'DOMAIN-SUFFIX,ads.example.com' for item in decisions))
        self.assertEqual(compact_domains(kept), (kept, []))

    def test_exact_rules_do_not_cover_children_or_invent_a_parent(self):
        rules = {'DOMAIN,a.example.com', 'DOMAIN,b.example.com', 'DOMAIN,child.a.example.com'}
        self.assertEqual(compact_domains(rules), (rules, []))

    def test_outermost_retained_cover_and_both_origins_are_recorded(self):
        rules = {'DOMAIN-SUFFIX,example.com', 'DOMAIN-SUFFIX,ads.example.com',
                 'DOMAIN,child.ads.example.com'}
        index = RuleIndex()
        for number, rule in enumerate(sorted(rules), 1):
            index.add('clash', 'block', rule, {'source_id': 'fixture', 'line': number})
        kept, decisions = compact_domains(rules, index)
        self.assertEqual(kept, {'DOMAIN-SUFFIX,example.com'})
        for item in decisions:
            self.assertIn(item['covered_by'], kept)
            self.assertEqual(item['origins'], index.origins['clash', 'block', item['rule']])
            self.assertEqual(item['cover_origins'], index.origins['clash', 'block', item['covered_by']])

    def test_compact_before_allow_compilation_preserves_holes(self):
        rules = {'DOMAIN-SUFFIX,example.com', 'DOMAIN-SUFFIX,ads.example.com',
                 'DOMAIN,api.ads.example.com'}
        allowed = {'DOMAIN,api.ads.example.com', 'DOMAIN-SUFFIX,safe.example.com'}
        kept, _ = compact_domains(rules)
        compiled, _ = compile_allowlist(kept, allowed)
        self.assertEqual(len(compiled), 1)
        rule = next(iter(compiled))
        self.assertIn('DOMAIN,api.ads.example.com', rule)
        self.assertIn('DOMAIN-SUFFIX,safe.example.com', rule)

    def test_domain_matching_is_equivalent_on_boundary_cases(self):
        rules = {'DOMAIN-SUFFIX,ads.example.com', 'DOMAIN-SUFFIX,a.ads.example.com',
                 'DOMAIN,b.ads.example.com', 'DOMAIN,exact.example.org'}
        compacted, _ = compact_domains(rules)
        def matches(items, host):
            return any(host == rule.split(',')[1] or
                       (rule.startswith('DOMAIN-SUFFIX,') and host.endswith('.' + rule.split(',')[1]))
                       for rule in items)
        for host in ['ads.example.com', 'a.ads.example.com', 'child.a.ads.example.com',
                     'b.ads.example.com', 'other.ads.example.com', 'notads.example.com',
                     'example.com', 'exact.example.org', 'child.exact.example.org']:
            self.assertEqual(matches(rules, host), matches(compacted, host), host)
