import json
import sys
import shutil
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import dashboard
import readme_panels
import readme_stats
import regional
import release_slot
import subscription_qr


class MonitorTests(unittest.TestCase):
    def test_upload_recovery_only_for_matching_request(self):
        import hashlib
        import time
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / regional.REQUEST
            regional.save(source, dict(id="21-1", time=int(time.time()), items=[]))
            result = dict(id="21-1", digest=hashlib.sha256(source.read_bytes()).hexdigest(), hits=[])
            regional.save(root / regional.RESPONSE, result)
            with patch.object(regional, "relay", return_value=b"11") as relay, patch.object(
                    regional, "candidates", side_effect=ValueError("new request")):
                self.assertEqual(regional.node_once("fixture/test", 1, None, root), b"11")
                relay.assert_called_with("fixture/test", root / regional.RESPONSE, True)
                regional.save(source, dict(id="21-1", time=int(time.time()), items=[1]))
                with self.assertRaisesRegex(ValueError, "new request"):
                    regional.node_once("fixture/test", 1, None, root)
                self.assertEqual(relay.call_count, 3)

    def test_staged_publish_is_consistent(self):
        import os
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for fn in readme_stats.LANGS:
                shutil.copy(ROOT/fn, root/fn)
            (root/'previous.json').write_text('{"updated_at":"2026-12-20T01:38:00+00:00"}')
            (root/'previous.m3u').write_text("#EXTM3U\nhttps://example.org/a\nhttps://example.org/b\n")
            (root/'live.m3u').write_text("#EXTM3U\nhttps://example.org/b\nhttps://example.org/c\n")
            status = dict(updated_at="2026-12-20T07:10:00+00:00", total_scanned=5,
                          healthy_streams=4, published_streams=2, unique_channels=2)
            (root/'status.json').write_text(json.dumps(status))
            slot = int(dashboard.dt("2026-12-20T07:37:00+00:00").timestamp())
            cwd = Path.cwd()
            try:
                os.chdir(root)
                with patch.object(sys, 'argv', ['release_slot.py','stamp',str(slot),'previous.json']), patch.object(release_slot.time, 'time', return_value=slot):
                    release_slot.main()
            finally:
                os.chdir(cwd)
            saved = json.loads((root/'status.json').read_bytes())
            self.assertEqual(saved['changes'], dict(added=1, removed=1))
            points = json.loads((root/'docs/dashboard/history.json').read_bytes())
            self.assertEqual(points[0]['changes'], saved['changes'])
            for fn in readme_stats.LANGS:
                text = (root/fn).read_text(encoding='utf8')
                self.assertIn('+1 / −1', text)
                self.assertIn('12-20 15:37', text)
            for file in (root/'docs/dashboard').glob('*.svg'):
                ElementTree.parse(file)

    def test_qr_assets(self):
        for key, url in subscription_qr.targets().items():
            self.assertTrue(url.startswith(readme_stats.CDN+'/'))
            self.assertTrue((ROOT/'docs/qr'/(key+'.png')).read_bytes().startswith(b'\x89PNG'))
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'docs/qr/raw').mkdir(parents=True)
            (root/'playlists').mkdir()
            (root/'docs/qr/raw/domestic.png').touch()
            data = dict(categories={'domestic':dict(streams=1)})
            self.assertNotIn('domestic.png', readme_stats.render(root,data,0))
            for ext in ('m3u','txt'):
                (root/'playlists'/('domestic.'+ext)).touch()
            self.assertIn('docs/qr/raw/domestic.png',readme_stats.render(root,data,0))
            data['subscription_url']='https://gcore.jsdelivr.net/gh/other/fork@main/live.m3u'
            self.assertNotIn('domestic.png',readme_stats.render(root,data,0))

    def test_seven_entries(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            path=root/'docs/dashboard/history.json'
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps([dict(time=f"2026-12-{i:02d}T01:00:00Z", scanned=2, healthy=1)
                                        for i in range(1,10)]))
            section='\n'.join(readme_stats.logbook(root,lambda s:s.split('|')[0]))
            self.assertIn("12-03",section)
            self.assertNotIn("12-02",section)
            self.assertEqual(section.count("50.00%"),7)

    def test_relay_short_outage(self):
        from subprocess import CalledProcessError
        with patch.dict(regional.os.environ, REGION_TOKEN="unit-test"), patch.object(
                regional.subprocess, "check_output", side_effect=[b'true',CalledProcessError(1, 'gh'),b'ok']) as calls, patch.object(regional.time,"sleep"):
            regional.relay('test/fixture',Path('example'),True)
            self.assertEqual(calls.call_count,3)
        with patch.dict(regional.os.environ, REGION_TOKEN="unit-test"), patch.object(
                regional.subprocess, "check_output", return_value=b'false') as calls:
            with self.assertRaises(ValueError):
                regional.relay('test/fixture',Path('example'),True)
            self.assertEqual(calls.call_count,1)

    def test_panel_without_measurements(self):
        for i in range(4):
            for xml in (readme_panels.health({},i), readme_panels.breakdown({}, {}, i), readme_panels.timeline({}, i)):
                ElementTree.fromstring(xml)
            self.assertNotIn("0.0%", readme_panels.health({},i))
