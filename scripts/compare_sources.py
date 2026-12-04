#!/usr/bin/env python3
"""Compare pinned DNS sources and the candidate in isolated real engines. MIT.

Reference Mihomo outputs are explicit conversions of each source's DNS file,
not their official Clash products. Results describe rule matching, not App UX.
"""
import argparse
import functools
import http.server
import json
from pathlib import Path
import platform
import socketserver
import sys
import tempfile

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.build import yaml_payload
from scripts.rules.parsers import parse_adguard, adguard_to_classical
from scripts.rules.allowlist import compile_allowlist
from scripts.smoke_engines import (QuietHandler, DNSHandler, serve, install_engine,
                                   platform_id, check_mihomo, check_adguard)
from scripts.validate import ROOT, digest


def reference(source, snapshot, directory):
    if source['format'] != 'adguard':
        raise ValueError('comparison references require native DNS inputs')
    data = snapshot.read_bytes()
    if digest(data) != source['sha256']:
        raise ValueError('reference source hash mismatch: ' + source['id'])
    text = data.decode('utf-8-sig')
    blocked, allowed = parse_adguard(text)
    clash, _ = compile_allowlist(adguard_to_classical(blocked), adguard_to_classical(allowed))
    directory.mkdir()
    # Exact DNS input, with no project protection or local rules applied.
    (directory / 'adguard.txt').write_bytes(data)
    (directory / 'clash.yaml').write_text(yaml_payload(clash, '# Converted DNS comparison only\n'))
    counts = {'clash_block': len(clash), 'adguard_block': len(blocked), 'adguard_allow': len(allowed)}
    # AdGuard Home v1.0.0 includes supported ABP headers in filter metadata,
    # although they are not matching rules. Preserve the original input bytes.
    headers = sum(line.strip() in {'[Adblock Plus]', '[Adblock Plus 2.0]'}
                  for line in text.splitlines())
    (directory / 'report.json').write_text(json.dumps({
        'counts': counts,
        'adguard_filter_rules_count': len(blocked) + len(allowed) + headers}))
    return counts


def compare(candidate, cache):
    report = json.loads((candidate / 'report.json').read_text())
    for name, expected in report['output_sha256'].items():
        if digest((candidate / name).read_bytes()) != expected:
            raise ValueError('candidate output hash mismatch: ' + name)
    config_path = candidate / 'sources/config/validation.json'
    scenarios_path = candidate / 'sources/tests/scenarios.json'
    cases = json.loads(scenarios_path.read_text())['cases']
    selected_platform = platform_id(platform.system(), platform.machine())
    pins = json.loads(config_path.read_text())['engines'].get(selected_platform)
    if not pins or set(pins) != {'mihomo', 'adguard'}:
        raise ValueError('comparison platform has no pinned engines')
    # Compare complete native inputs, including blocks withheld by admission.
    # DNS-only sources may contain patterns that cannot become Clash rules.
    sources = [source for source in report['sources']
               if source['format'] == 'adguard' and
               {'clash', 'adguard'} <= set(source['targets'])]
    if not sources:
        raise ValueError('comparison requires a native DNS source targeting both clash and adguard')
    result = {'schema_version': 1, 'status': 'complete', 'platform': selected_platform,
              'scope': 'controlled-rule-matching; not real App acceptance or a general effectiveness ranking',
              'reference_format': 'native AdGuard DNS; Mihomo converted from that same DNS list',
              'actual_app_acceptance': 'not-performed', 'scenario_sha256': digest(scenarios_path.read_bytes()),
              'output_sha256': report['output_sha256'], 'validation_config_sha256': digest(config_path.read_bytes()),
              'references': {}, 'variants': {}}
    with tempfile.TemporaryDirectory(prefix='adblock-comparison-') as temporary:
        work = Path(temporary)
        variants = {'project': candidate}
        for source in sources:
            source_id = source['id']
            if source_id == 'project':
                raise ValueError('comparison source id is reserved: project')
            directory = work / source_id
            reference(source, candidate / source['snapshot'], directory)
            variants[source_id] = directory
            result['references'][source_id] = {key: source.get(key) for key in
                                               ['resolved_url', 'upstream_commit', 'sha256', 'block_policy']}
        binaries = {name: install_engine(spec, cache, name)[0] for name, spec in pins.items()}
        with serve(socketserver.ThreadingUDPServer(('127.0.0.1', 0), DNSHandler)) as dns_port:
            for name, directory in variants.items():
                result['variants'][name] = {'counts': json.loads((directory / 'report.json').read_text())['counts'],
                                            'engines': {}}
                handler = functools.partial(QuietHandler, directory=str(directory.resolve()))
                with serve(http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)) as http_port:
                    for engine, target in [('mihomo', 'clash'), ('adguard', 'adguard')]:
                        run_dir = work / (name + '-' + engine)
                        run_dir.mkdir()
                        selected = [case for case in cases if target in case['targets']]
                        if engine == 'mihomo':
                            checks = check_mihomo(binaries[engine], directory, selected, run_dir, http_port, strict=False)
                        else:
                            checks = check_adguard(binaries[engine], directory, selected, run_dir, http_port,
                                                   dns_port, strict=False)
                        result['variants'][name]['engines'][engine] = {
                            'version': pins[engine]['version'], 'archive_sha256': pins[engine]['sha256'],
                            'cases': checks, 'expected_matches': sum(case['status'] == 'passed' for case in checks),
                            'case_count': len(checks)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--cache', type=Path, default=ROOT / '.engine-cache')
    args = parser.parse_args()
    # Comparison results are temporary evidence, never part of a sealed release.
    if args.output.resolve() == args.candidate.resolve() or args.candidate.resolve() in args.output.resolve().parents:
        parser.error('comparison output must be outside the candidate')
    try:
        result = compare(args.candidate, args.cache)
    except (OSError, ValueError, KeyError, RuntimeError) as error:
        result = {'status': 'failed', 'reason': str(error)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(result['status'])
    return 0 if result['status'] == 'complete' else 1


if __name__ == '__main__':
    sys.exit(main())
