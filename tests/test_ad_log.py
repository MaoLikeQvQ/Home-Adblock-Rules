import ipaddress
import json
from pathlib import Path
import tempfile
import threading
import unittest
from http.server import HTTPServer
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request
from uuid import uuid4

from tools.ad_log import collect, fetch_json, handler_for, receiver_url, upload


def connection(identifier, host='', *, client='192.0.2.5', chain='DIRECT', provider='', sniff=''):
    return {'id': identifier, 'metadata': {'sourceIP': client, 'destinationIP': '198.51.100.1',
                                           'host': host, 'sniffHost': sniff, 'inboundUser': 'private'},
            'chains': [chain], 'rulePayload': provider}


class AdLogTests(unittest.TestCase):
    def test_device_capture_collects_new_domains_only_and_deduplicates(self):
        old = connection('old', 'old.example.test')
        new = connection('one', 'Ads.Example.Test.')
        sampled = [old, new, connection('other', 'private.example.test', client='192.0.2.6'),
                   connection('blocked', 'blocked.example.test', chain='REJECT-DROP'),
                   connection('provider', 'known.example.test', provider='home-adblock'),
                   connection('literal', '198.51.100.1'), connection('router', 'router.home.arpa'),
                   connection('sniff', sniff='ads.example.test')]
        with patch('tools.ad_log.time.monotonic', side_effect=[0, 0, 0.5, 1]), \
                patch('tools.ad_log.time.sleep'):
            result = collect(lambda: {'connections': sampled}, {'connections': [old]},
                             ipaddress.ip_address('192.0.2.5'), 1, 0.5, 'home-adblock', '广告测试')
        self.assertEqual(result['domains'], [{'domain': 'ads.example.test', 'connections': 2}])
        self.assertNotIn('192.0.2.5', json.dumps(result))
        self.assertNotIn('198.51.100.1', json.dumps(result))

    def test_receiver_auth_schema_and_idempotent_storage(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            with HTTPServer(('127.0.0.1', 0), handler_for(path, 'test-token')) as server:
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    endpoint = receiver_url(f'http://127.0.0.1:{server.server_port}')
                    batch = {'schema_version': 1, 'capture_id': str(uuid4()), 'label': '测试',
                             'domains': [{'domain': 'ads.example.test', 'connections': 2}]}
                    with self.assertRaises(HTTPError) as rejection:
                        upload(batch, endpoint, 'bad-token')
                    self.assertEqual(rejection.exception.code, 401)
                    rejection.exception.close()
                    unsafe = {**batch, 'sourceIP': '192.0.2.5'}
                    request = Request(endpoint, json.dumps(unsafe).encode(), headers={
                        'Authorization': 'Bearer test-token', 'Content-Type': 'application/json'})
                    with self.assertRaises(HTTPError) as invalid:
                        fetch_json(request, 4096)
                    self.assertEqual(invalid.exception.code, 400)
                    invalid.exception.close()
                    self.assertEqual(list(path.iterdir()), [])
                    for _ in range(2):
                        self.assertEqual(upload(batch, endpoint, 'test-token')['capture_id'], batch['capture_id'])
                    self.assertEqual(len(list(path.iterdir())), 1)
                    self.assertEqual(json.loads(next(path.iterdir()).read_text()), batch)
                finally:
                    server.shutdown()
                    thread.join()


if __name__ == '__main__':
    unittest.main()
