"""Relay regressions without external requests or live credentials."""
from contextlib import redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import joint_probe
import regional
import relay_transport as rt
import sync


class TransportTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.root = Path(td.name)
        self.path = self.root/regional.REQUEST
        env = patch.dict(os.environ, {"REGION_TOKEN":"unit-secret","HTTPS_PROXY":"test-proxy"},clear=True)
        env.start()
        self.addCleanup(env.stop)

    def test_fallback_scoped_and_sanitized(self):
        failure = subprocess.CalledProcessError(1,"gh",stderr=b"proxyconnect tcp unit-secret")
        buf = io.StringIO()
        with patch("subprocess.check_output",side_effect=[failure,b"ok"]) as call, \
                patch("time.sleep"), redirect_stdout(buf):
            rt.run("metadata",["api"],time.monotonic()+65)
        self.assertNotIn("unit-secret",buf.getvalue())
        self.assertIn("reason=proxy",buf.getvalue())
        self.assertNotIn("HTTPS_PROXY",call.call_args.kwargs["env"])
        self.assertIn("HTTPS_PROXY",os.environ)

    def test_no_auth_or_rate_limit_bypass(self):
        for text in (b"HTTP 401",b"HTTP 403",b"HTTP 429",b"x509: unknown certificate"):
            exc = subprocess.CalledProcessError(1,"gh",stderr=text)
            with patch("subprocess.check_output",side_effect=exc) as call, self.assertRaises(type(exc)):
                rt.run("privacy",[],time.monotonic()+65)
            self.assertEqual(call.call_count,1)

    def metadata(self, payload):
        return json.dumps({"assets":[dict(id=333,name=self.path.name,size=len(payload),
                  digest="sha256:"+hashlib.sha256(payload).hexdigest())]}).encode()

    def test_ambiguous_upload_no_second_clobber(self):
        self.path.write_bytes(b"data")
        replies = [b"true",subprocess.TimeoutExpired("gh",1),self.metadata(b"data")]
        with patch("subprocess.check_output",side_effect=replies) as call,patch("time.sleep"):
            rt.transfer("test/repo",self.path,True)
        self.assertEqual(sum("upload" in c.args[0] for c in call.call_args_list),1)

    def test_download_by_asset_id_before_replace(self):
        self.path.write_bytes(b"old")
        for raw in (b"bad",b"new"):
            replies = [b"true",self.metadata(b"new"),raw]
            with patch("subprocess.check_output",side_effect=replies) as call:
                if raw==b"bad":
                    with self.assertRaises(ValueError):
                        rt.transfer("test/repo",self.path)
                    self.assertEqual(self.path.read_bytes(),b"old")
                else:
                    self.assertEqual(rt.transfer("test/repo",self.path),b"333")
                    self.assertEqual(self.path.read_bytes(),b"new")
                self.assertIn("repos/test/repo/releases/assets/333",call.call_args.args[0])

    def test_restart_only_replays_bound_result(self):
        folder = self.root/"state"
        folder.mkdir()
        regional.save(self.path,dict(id="10-1",time=int(time.time())-1820,items=[]))
        result = dict(id="10-1",digest=hashlib.sha256(self.path.read_bytes()).hexdigest(),hits=[])
        regional.save(folder/regional.RESPONSE,result)
        with patch.dict(os.environ,STREAMTV_NODE_STATE=str(folder)), \
                patch.object(regional,"relay",return_value=b"123") as relay, \
                patch.object(regional,"candidates",side_effect=AssertionError("no new probe")):
            regional.node_once("test/repo",32,None,self.root)
            relay.assert_called_with("test/repo",folder/regional.RESPONSE,True)
            regional.save(self.path,dict(id="11-1",time=int(time.time())-1820,items=[]))
            relay.reset_mock()
            regional.node_once("test/repo",32,None,self.root)
            self.assertEqual(relay.call_count,1)

    def test_defer_only_redundant_routes_and_keep_shared_index(self):
        entries = [sync.ChannelEntry(name,"https://example.org/"+str(i),"News")
                   for i,name in enumerate(["A","A","B","C","A"])]
        policy = {}
        rows = list(joint_probe.request_order(entries,{"4"},lambda u:u[-1],lambda e:"",str,
                                               {"0","2"},1,policy))
        self.assertEqual(rows[0].url,entries[4].url)
        self.assertEqual(rows[-1].url,entries[0].url)
        self.assertEqual(policy["weak_deferred"],1)
        self.assertEqual(len(rows),5)
        request = dict(domestic_policy=policy,items=[[e.name,e.url,e.group] for e in rows])
        self.assertEqual(len(regional.candidates(request)),4)
        self.assertEqual(len(regional.candidates(request,"hongkong")),5)
