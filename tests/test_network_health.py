"""Offline regression tests for domestic probe accounting and relay failures."""
import asyncio
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import unittest
from unittest.mock import patch,AsyncMock

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import network_health as net
import probe_tuning
import relay_transport as rt
import sync
import v4_engine as engine


class NetworkTests(unittest.IsolatedAsyncioTestCase):
    async def test_no_dns_amplification(self):
        pool=sync.AsyncHttpPool()
        budget=engine.ProbeBudget(time.monotonic()+30)
        budget.mainland=True
        entries=[sync.ChannelEntry("Station",f"https://station.example.org/{i}","news") for i in range(30)]
        with patch.object(asyncio.get_running_loop(),"getaddrinfo",new=AsyncMock(side_effect=TimeoutError())) as dns:
            await sync.probe_streams_async(entries,pool=pool,budget=budget,concurrency=8,log_progress=False)
        self.assertEqual(dns.await_count,2)
        self.assertEqual(budget.failures,{"dns":1,"dns_hold":29})
        self.assertEqual(len(budget.unreached),29)
        self.assertFalse(budget.losses)
        self.assertEqual(pool.health.metrics["host_deferred"],0)
        await pool.close()

    async def test_retry_then_resolution(self):
        pool=sync.AsyncHttpPool()
        answer=[(2,1,0,"",("8.8.8.8",80)),(2,1,0,"",("127.0.0.1",80))]
        with patch.object(asyncio.get_running_loop(),"getaddrinfo",new=AsyncMock(side_effect=[TimeoutError(),answer])) as dns:
            values=await asyncio.gather(*(pool._resolve("station.example.org",80) for _ in range(8)))
            self.assertEqual(values,[["8.8.8.8"]]*8)
            self.assertEqual(dns.await_count,2)
            self.assertEqual(pool.health.metrics["dns_recovered"],1)

    async def test_expiry_and_private_block(self):
        pool=sync.AsyncHttpPool()
        answer=[(2,1,0,"",("127.0.0.1",80))]
        with patch.object(asyncio.get_running_loop(),"getaddrinfo",new=AsyncMock(side_effect=[socket.gaierror(socket.EAI_NONAME,"missing"),answer])):
            with self.assertRaises(socket.gaierror):
                await pool._resolve("station.example.org",80)
            with self.assertRaises(net.Deferred):
                await pool._resolve("station.example.org",80)
            pool.health.negative["station.example.org"]=0
            with self.assertRaises(PermissionError):
                await pool._resolve("station.example.org",80)

    async def test_real_tcp_accounting_on_isolated_loopback(self):
        async def handle(reader,writer):
            writer.close()
            await writer.wait_closed()
        server=await asyncio.start_server(handle,"127.0.0.1",0)
        async with server:
            h=net.Health()
            _,w,_=await h.connect("127.0.0.1",server.sockets[0].getsockname()[1],None,None,2)
            w.close()
            await w.wait_closed()
            self.assertEqual(h.metrics,{"tcp_total":1,"tcp_ok":1})

    async def test_single_recovery_attempt(self):
        h=net.Health()
        stats=[0,18]
        with self.assertRaises(net.Deferred):
            h.admit("station",stats,18)
        h.cooling["station"]=0
        h.admit("station",stats,18)
        with self.assertRaises(net.Deferred):
            h.admit("station",stats,18)
        h.finish("station",stats,True)
        h.admit("station",stats,18)
        self.assertEqual(h.metrics["host_recovered"],1)
        self.assertEqual(stats,[1,0])


class RelayTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ,{"HTTPS_PROXY":"mock","REGION_TOKEN":"dummy"},clear=True))
        for name in ("HOLD","PATHS","ERRORS"):
            self.enterContext(patch.dict(getattr(rt,name),{},clear=True))
        self.enterContext(patch.object(rt,"RATE_UNTIL",0))
        self.enterContext(patch.object(rt,"HISTORY",rt.deque(maxlen=128)))

    def test_timeout_first_retries_default(self):
        with patch("subprocess.check_output",side_effect=[subprocess.TimeoutExpired("gh",12),b"ok"]) as run,patch("time.sleep"):
            rt.run("privacy",[],time.monotonic()+65)
            self.assertTrue(all("HTTPS_PROXY" in c.kwargs["env"] for c in run.call_args_list))
        self.assertEqual(rt.telemetry()["recovered"],1)
        self.assertEqual(rt.telemetry()["timeouts"],1)

    def test_direct_hold_then_recover(self):
        for _ in range(2):
            rt.remember("privacy",True,False)
        self.assertFalse(rt.prefer_direct("privacy"))
        with patch("subprocess.check_output",side_effect=[subprocess.CalledProcessError(1,"gh",stderr=b"proxyconnect"),b"ok"]) as run,patch("time.sleep"):
            rt.run("privacy",[],time.monotonic()+65)
            self.assertIn("HTTPS_PROXY",run.call_args.kwargs["env"])
        rt.remember("privacy",True,True)
        self.assertEqual(rt.HOLD["privacy"],(0,0))

    def test_one_control_probe_after_cooldown(self):
        rt.HOLD["metadata"]=(2,time.monotonic()-1)
        self.assertTrue(rt.prefer_direct("metadata"))
        self.assertFalse(rt.prefer_direct("metadata"))
        self.assertFalse(rt.prefer_direct("upload"))

    def test_rate_limit_cooldown(self):
        err=subprocess.CalledProcessError(1,"gh",stderr=b"HTTP 429\nRetry-After: 90")
        with patch("subprocess.check_output",side_effect=err) as run:
            with self.assertRaises(subprocess.CalledProcessError):
                rt.transfer("test/repo",Path("dummy"))
            self.assertGreater(rt.RATE_UNTIL,time.monotonic()+85)
            with self.assertRaises(TimeoutError):
                rt.transfer("test/repo",Path("dummy"))
            run.assert_called_once()

    def test_public_telemetry_is_numeric(self):
        self.assertEqual(probe_tuning.public_tuning({"network":{"dns_ok":1,"tcp_ok":"private","host":12},
                  "relay":{"direct_ms":True,"default_ok":3}}),{"network":{"dns_ok":1},"relay":{"default_ok":3}})
