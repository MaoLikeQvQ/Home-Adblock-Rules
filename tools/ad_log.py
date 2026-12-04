#!/usr/bin/env python3
"""Sample Mihomo connections and upload domain counts to a local receiver."""

import argparse
from collections import Counter
from http.server import BaseHTTPRequestHandler, HTTPServer
import hmac
import ipaddress
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
from uuid import UUID, uuid4


MAX_CONTROLLER_BYTES = 8 * 1024 * 1024
MAX_UPLOAD_BYTES = 1024 * 1024
MAX_DOMAINS = 2000
MAX_CONNECTION_IDS = 100000
BLOCKING_CHAINS = {'REJECT', 'REJECT-DROP'}
LOCAL_SUFFIXES = ('.local', '.lan', '.internal', '.home', '.home.arpa', '.localhost')
LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z')
LABEL_TEXT = re.compile(r'[\w .-]{1,48}\Z')
UPLOAD_PATH = '/v1/ad-observations'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = build_opener(ProxyHandler({}), NoRedirect())


def normalize_domain(value):
    if not isinstance(value, str):
        return None
    try:
        name = value.rstrip('.').encode('idna').decode('ascii').lower()
    except UnicodeError:
        return None
    if len(name) > 253 or '.' not in name or name.endswith(LOCAL_SUFFIXES):
        return None
    if not all(LABEL.fullmatch(part) for part in name.split('.')):
        return None
    if name.rsplit('.', 1)[-1].isdigit():
        return None
    return name


def fetch_json(request, maximum):
    with OPENER.open(request, timeout=8) as response:
        body = response.read(maximum + 1)
    if len(body) > maximum:
        raise ValueError('response exceeds byte limit')
    return json.loads(body)


def controller_url(base):
    url = urlsplit(base)
    if (url.scheme not in {'http', 'https'} or not url.hostname or url.username is not None
            or url.path not in {'', '/'} or url.query or url.fragment):
        raise ValueError('controller must be an HTTP(S) origin without credentials')
    return base.rstrip('/') + '/connections'


def receiver_url(base):
    url = urlsplit(base)
    if (url.scheme != 'http' or url.hostname != '127.0.0.1' or url.username is not None
            or not url.port or url.path not in {'', '/'} or url.query or url.fragment):
        raise ValueError('receiver must be http://127.0.0.1:<port>')
    return base.rstrip('/') + UPLOAD_PATH


def connected_devices(payload, client_ip):
    connections = payload.get('connections') if isinstance(payload, dict) else None
    if connections is None and isinstance(payload, dict) and 'connections' in payload:
        return
    if not isinstance(connections, list):
        raise ValueError('invalid Mihomo connections response')
    for connection in connections:
        if not isinstance(connection, dict):
            continue
        metadata = connection.get('metadata')
        identifier = connection.get('id')
        if not isinstance(metadata, dict) or not isinstance(identifier, str) or not identifier:
            continue
        try:
            source_ip = ipaddress.ip_address(metadata.get('sourceIP'))
        except ValueError:
            continue
        if source_ip == client_ip:
            yield identifier, connection, metadata


def collect(read_snapshot, baseline, client_ip, seconds, interval, provider, label):
    seen = {identifier for identifier, _, _ in connected_devices(baseline, client_ip)}
    counts = Counter()
    deadline = time.monotonic() + seconds
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        time.sleep(min(remaining, interval))
        for identifier, connection, metadata in connected_devices(read_snapshot(), client_ip):
            if identifier in seen:
                continue
            if len(seen) >= MAX_CONNECTION_IDS:
                raise ValueError('capture exceeded connection limit, use a shorter window')
            seen.add(identifier)
            chains = connection.get('chains')
            if not isinstance(chains, list) or not chains or not all(isinstance(x, str) for x in chains):
                continue
            if any(x.upper() in BLOCKING_CHAINS for x in chains) or connection.get('rulePayload') == provider:
                continue
            host = normalize_domain(metadata.get('host')) or normalize_domain(metadata.get('sniffHost'))
            if host:
                if host not in counts and len(counts) >= MAX_DOMAINS:
                    raise ValueError('capture exceeded domain limit, use a shorter window')
                counts[host] += 1
    return {
        'schema_version': 1, 'capture_id': str(uuid4()), 'label': label,
        'domains': [{'domain': host, 'connections': count}
                    for host, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))],
    }


def validate_batch(value):
    if not isinstance(value, dict) or set(value) != {'schema_version', 'capture_id', 'label', 'domains'}:
        raise ValueError('invalid upload fields')
    if type(value['schema_version']) is not int or value['schema_version'] != 1:
        raise ValueError('invalid upload version')
    identifier = value['capture_id']
    if not isinstance(identifier, str) or str(UUID(identifier)) != identifier:
        raise ValueError('invalid capture ID')
    label = value['label']
    if not isinstance(label, str) or not LABEL_TEXT.fullmatch(label):
        raise ValueError('invalid capture label')
    domains = value['domains']
    if not isinstance(domains, list) or not 1 <= len(domains) <= MAX_DOMAINS:
        raise ValueError('invalid domain list')
    seen = set()
    for item in domains:
        if not isinstance(item, dict) or set(item) != {'domain', 'connections'}:
            raise ValueError('invalid domain entry')
        name = item['domain']
        if not isinstance(name, str) or normalize_domain(name) != name or name in seen:
            raise ValueError('invalid or duplicate domain')
        count = item['connections']
        if type(count) is not int or not 1 <= count <= MAX_CONNECTION_IDS:
            raise ValueError('invalid connection count')
        seen.add(name)


def save_batch(output, value):
    target = output / (value['capture_id'] + '.json')
    data = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')
    if target.exists():
        return 200 if target.read_bytes() == data else 409
    with tempfile.NamedTemporaryFile(dir=output, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(data)
            handle.close()
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)
    return 201


def handler_for(output, token):
    expected_authorization = ('Bearer ' + token).encode()

    class Receiver(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(8)
            super().setup()

        def reply(self, status, value):
            body = json.dumps(value).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            if self.path != UPLOAD_PATH:
                self.reply(404, {'error': 'unknown endpoint'})
                return
            authorization = self.headers.get('Authorization', '').encode()
            if not hmac.compare_digest(authorization, expected_authorization):
                self.reply(401, {'error': 'invalid upload token'})
                return
            if self.headers.get_content_type() != 'application/json':
                self.reply(415, {'error': 'expected JSON'})
                return
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= MAX_UPLOAD_BYTES:
                    self.reply(413, {'error': 'invalid payload size'})
                    return
                value = json.loads(self.rfile.read(length))
                validate_batch(value)
                status = save_batch(output, value)
            except (ValueError, RecursionError):
                self.reply(400, {'error': 'invalid capture'})
                return
            except OSError:
                self.reply(500, {'error': 'could not save capture'})
                return
            if status == 409:
                self.reply(status, {'error': 'capture ID already used'})
            else:
                self.reply(status, {'capture_id': value['capture_id'], 'domains': len(value['domains'])})

        def log_message(self, format, *args):
            pass

    return Receiver


def upload(batch, destination, token):
    validate_batch(batch)
    request = Request(destination, json.dumps(batch).encode(), headers={
        'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
    reply = fetch_json(request, 4096)
    expected = {'capture_id': batch['capture_id'], 'domains': len(batch['domains'])}
    if reply != expected:
        raise ValueError('receiver did not acknowledge this capture')
    return reply


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    receive = commands.add_parser('receive', help='save batches on this machine')
    receive.add_argument('--output', type=Path, default=Path('work/ad-observations'))
    receive.add_argument('--port', type=int, default=8765)
    capture = commands.add_parser('capture', help='sample one device and upload aggregate counts')
    capture.add_argument('--controller', required=True, help='Mihomo controller HTTP(S) origin')
    capture.add_argument('--client-ip', type=ipaddress.ip_address, required=True, help='device as seen by Mihomo')
    capture.add_argument('--receiver', default='http://127.0.0.1:8765')
    capture.add_argument('--provider', default='home-adblock')
    capture.add_argument('--label', default='测试', help='optional App or scenario label, up to 48 characters')
    capture.add_argument('--seconds', type=int, default=30)
    capture.add_argument('--interval', type=float, default=0.5)
    args = parser.parse_args()
    token = os.getenv('AD_LOG_UPLOAD_TOKEN', '')
    if not token or not token.isascii() or any(char.isspace() for char in token):
        parser.error('set AD_LOG_UPLOAD_TOKEN to the same nonempty ASCII token in both processes')

    try:
        if args.command == 'receive':
            args.output.mkdir(parents=True, mode=0o700, exist_ok=True)
            with HTTPServer(('127.0.0.1', args.port), handler_for(args.output, token)) as server:
                print(f'Listening on http://127.0.0.1:{server.server_port}{UPLOAD_PATH}', flush=True)
                server.serve_forever()
            return 0

        if not (1 <= args.seconds <= 600 and 0.2 <= args.interval <= 10 and LABEL_TEXT.fullmatch(args.label)):
            parser.error('use --seconds 1..600, --interval 0.2..10 and a valid label')
        endpoint = controller_url(args.controller)
        destination = receiver_url(args.receiver)
        secret = os.getenv('MIHOMO_SECRET')
        headers = {'Authorization': 'Bearer ' + secret} if secret else {}

        def read_snapshot():
            return fetch_json(Request(endpoint, headers=headers), MAX_CONTROLLER_BYTES)

        baseline = read_snapshot()
        print(f'Sampling for {args.seconds} seconds. Reproduce the ad now.', flush=True)
        batch = collect(read_snapshot, baseline, args.client_ip, args.seconds, args.interval, args.provider, args.label)
        if not batch['domains']:
            print('No eligible active connections with domains were observed.')
            return 0
        reply = upload(batch, destination, token)
        print(f"Uploaded {reply['domains']} domains. Capture ID: {reply['capture_id']}")
        return 0
    except KeyboardInterrupt:
        return 130
    except URLError as error:
        print(f'HTTP request failed: {error}', file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f'Capture or receiver failed: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
