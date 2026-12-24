"""A node that others can reach, and that works for a person who has to be asked.

  * limits at the door: size, time, how many from one address; nothing of it for this machine itself;
  * whom it calls: nobody inside its own network because somebody outside says so;
  * HTTPS with the node's own certificate; no plain HTTP on a public address unless it was asked for;
  * a full table of negotiations is cleared of strangers first;
  * a human principal: what was let through waits, goods that arrived wait with the money in escrow;
  * a request is bought for by its words, what is merely close is shown;
  * the principal's page: every action, no way in without the token, nothing of others' text run as code.
"""

import asyncio
import contextlib
import datetime
import ipaddress
import json
import re
import ssl
import threading
import time
from collections import Counter
from types import SimpleNamespace

import httpx
import pytest

from agora import clock
from agora.a2a.client import ROUND, A2AClient, Patience
from agora.a2a.egress import Egress, machine_at, ours, reach
from agora.a2a.egress import client as guarded_client
from agora.a2a.limits import Limits, doorman
from agora.agents.base import AgoraAgent, Peer
from agora.agents.consumer import Reaction
from agora.crypto import KeyPair
from agora.mind.profile import Need
from agora.node import store as st
from agora.node.config import ConfigError, parse_config
from agora.node.localnet import free_ports
from agora.node.page import Page, buyers_view
from agora.node.principal import HumanPrincipal
from agora.node.runtime import Node, Services, serve_app
from agora.protocol.schema import INFORMATION, PHYSICAL, make_offer, verify_offer
from agora.ranking.pipeline import Candidate
from agora.sim.mock_llm import MockLLM
from agora.skills.market import words_found
from agora.skills.wording import points_asked
from tests.test_hardening import cand, shelf, shop_of
from tests.test_node import doc
from tests.test_prosumer import run

DAY = 86400.0


# --------------------------------------------------------------------------- the door


async def hello(scope, receive, send):
    body = b""
    while True:
        m = await receive()
        body += m.get("body", b"")
        if not m.get("more_body"):
            break
    await send({"type": "http.response.start", "status": 200, "headers": []})
    await send({"type": "http.response.body", "body": str(len(body)).encode()})


def ask(gate, ip="203.0.113.7", body=b"x", headers=(), chunks=None, wait=0.0):
    async def go():
        got, parts = [], list(chunks if chunks is not None else [body])

        async def receive():
            if wait:
                await asyncio.sleep(wait)
            part = parts.pop(0)
            return {"type": "http.request", "body": part, "more_body": bool(parts)}

        async def send(m):
            got.append(m)
        hs = [(b"content-length", str(len(body)).encode())] if chunks is None else []
        await gate({"type": "http", "method": "POST", "path": "/a2a", "client": (ip, 1234), "headers": hs + list(headers)}, receive, send)
        return got[0]["status"], dict(got[0]["headers"]), got[1]["body"]
    return go()


def test_the_door_counts_by_address_and_turns_away_what_is_too_large_or_too_slow():
    async def scenario():
        gate = Limits(hello, max_body=1000, per_minute=60, burst=3, body_timeout_s=0.05)
        assert [(await ask(gate))[0] for _ in range(4)] == [200, 200, 200, 429]
        status, headers, _ = await ask(gate)
        assert status == 429 and 1 <= int(headers[b"retry-after"]) <= 2
        assert (await ask(gate, ip="203.0.113.8"))[0] == 200                    # another address is another matter
        for i in range(3):                                                       # one IPv6 network is one address
            assert (await ask(gate, ip=f"2001:db8:0:1::{i}"))[0] == 200
        assert (await ask(gate, ip="2001:db8:0:1:ffff::1"))[0] == 429 and (await ask(gate, ip="2001:db8:0:2::1"))[0] == 200
        assert (await ask(gate, ip="::ffff:203.0.113.7"))[0] == 429              # the first one again, in other clothes
        assert all([(await ask(gate, ip=ip))[0] == 200 for ip in ("127.0.0.1", "::1") for _ in range(20)])   # this machine
        # a header anyone can write is not believed, unless the node is told that a proxy writes it
        fake = [(b"x-forwarded-for", b"198.51.100.1, 198.51.100.2")]
        assert (await ask(gate, headers=fake))[0] == 429
        behind = Limits(hello, per_minute=60, burst=1, trust_forwarded_for=True)
        assert (await ask(behind, ip="127.0.0.1", headers=fake))[0] == 200 and behind.who(
            {"client": ("127.0.0.1", 1), "headers": fake}) == "198.51.100.2"     # the entry the proxy added, not the ones before
        assert (await ask(behind, ip="127.0.0.1", headers=fake))[0] == 429
        # size, announced or not; and time
        wide = Limits(hello, max_body=1000, body_timeout_s=0.05)
        assert (await ask(wide, body=b"x" * 1001))[0] == 413 and (await ask(wide, chunks=[b"x" * 600, b"x" * 600]))[0] == 413
        assert (await ask(wide, body=b"x" * 1000))[2] == b"1000" and (await ask(wide, chunks=[b"x"] * 9, wait=0.02))[0] == 408
        assert wide.refused == {408: 1, 413: 2, 429: 0}
        few = Limits(hello, max_clients=10)
        for i in range(50):
            await ask(few, ip=f"198.51.100.{i}")
        assert len(few.buckets) == 10                                            # what it remembers has a limit too
    asyncio.run(scenario())


def test_connections_on_which_nobody_says_anything_do_not_keep_others_out():
    async def scenario():
        server, task, port = await serve_app(hello, "127.0.0.1", 0, concurrent=12,
                                             protocol=doorman(per_address=8, headers_within_s=0.4, local=True))

        async def dial(first=b""):
            r, w = await asyncio.open_connection("127.0.0.1", port)
            if first:
                w.write(first)
            return r, w

        async def closed(r):
            return await asyncio.wait_for(r.read(), 3) == b""

        async def plain():
            async with httpx.AsyncClient(trust_env=False) as c:
                return (await c.get(f"http://127.0.0.1:{port}/")).status_code
        try:
            silent = [await dial() for _ in range(5)] + [await dial(b"GET / HTTP/1.1\r\nHost: x\r\n") for _ in range(2)]   # headers without an end
            assert await plain() == 200                                       # the eighth
            crowd = [await dial() for _ in range(6)]                          # one address, more than its share: these are closed at once
            assert all(await asyncio.gather(*(closed(r) for r, _ in crowd[1:])))
            t0 = asyncio.get_running_loop().time()
            assert all(await asyncio.gather(*(closed(r) for r, _ in silent))) and asyncio.get_running_loop().time() - t0 < 2
            # a connection in use is left alone, however long it lasts and with pauses between the requests
            r, w = await dial()
            for _ in range(3):
                await asyncio.sleep(0.25)
                w.write(b"GET / HTTP/1.1\r\nHost: x\r\n\r\n")
                assert (await asyncio.wait_for(r.readuntil(b"0\r\n\r\n"), 3)).startswith(b"HTTP/1.1 200")      # up to the last chunk
            for _, x in [*silent, *crowd, (r, w)]:
                x.close()
        finally:
            server.should_exit = True
            await task
    asyncio.run(scenario())


# --------------------------------------------------------------------------- whom it calls


def test_what_kind_of_address_it_is():
    for kind, addresses in {
        "public": ["8.8.8.8", "93.184.216.34", "2606:4700::1111", "::ffff:8.8.8.8", "64:ff9b::808:808"],
        "private": ["10.1.2.3", "172.16.0.9", "192.168.1.1", "100.64.3.4", "fd12:3456::1", "::ffff:10.0.0.1", "2002:a00:1::"],
        "none": ["127.0.0.1", "127.8.8.8", "0.0.0.0", "169.254.169.254", "224.0.0.1", "255.255.255.255", "240.0.0.1", "192.0.2.7", "::1", "::",
                 "fe80::1", "fe80::1%eth0", "ff02::1", "::ffff:127.0.0.1", "64:ff9b::7f00:1", "2002:7f00:1::", "2001:db8::1"]}.items():
        assert {a: reach(a) for a in addresses} == dict.fromkeys(addresses, kind)


def test_a_public_node_calls_nobody_inside_its_network_because_somebody_says_so():
    import httpcore  # noqa: PLC0415

    class Wire:
        def __init__(self):
            self.called = []

        async def connect_tcp(self, host, port, **kw):
            self.called.append((host, port))
            if host == "198.41.0.4":
                raise httpcore.ConnectError("nobody there")
            return "connected"

    async def scenario():
        dns = {"evil.example": ["127.0.0.1"], "both.example": ["10.0.0.5", "93.184.216.34"], "lan.example": ["10.0.0.5"],
               "meta.example": ["169.254.169.254"], "first-down.example": ["198.41.0.4", "93.184.216.34"], "bank.internal": ["10.0.0.9"]}
        asked = []

        def lookup(host, port):
            asked.append(host)
            if host not in dns and not host[0].isdigit():
                raise OSError("unknown name")
            return [(2, 1, 6, "", (a, port)) for a in dns.get(host, [host])]
        wire = Wire()
        guard = Egress(wire, named=["https://bank.internal:8443/", "http://127.0.0.1:9001"])
        guard.look_up = lookup
        for host in ("evil.example", "lan.example", "meta.example", "127.0.0.1", "169.254.169.254", "10.0.0.5", "nowhere.example"):
            with pytest.raises(httpcore.ConnectError):
                await guard.connect_tcp(host, 80)
        assert wire.called == [] and guard.refused == 6
        assert await guard.connect_tcp("both.example", 443) == "connected" and wire.called == [("93.184.216.34", 443)]
        # looked up once, and called at the address that was checked: the name is not asked again by anybody
        assert asked.count("both.example") == 1
        assert await guard.connect_tcp("first-down.example", 443) == "connected" and wire.called[-2:] == [("198.41.0.4", 443), ("93.184.216.34", 443)]
        # what the owner wrote down is called wherever it is, at that port
        assert await guard.connect_tcp("bank.internal", 8443) == "connected" and await guard.connect_tcp("127.0.0.1", 9001) == "connected"
        with pytest.raises(httpcore.ConnectError):
            await guard.connect_tcp("127.0.0.1", 9002)
        # this machine is not called at any of its addresses, unless the owner wrote it down
        guard.ours = lambda a: a == "93.184.216.34"
        with pytest.raises(httpcore.ConnectError):
            await guard.connect_tcp("both.example", 443)
        assert ours("127.0.0.1") and not ours("93.184.216.34") and not ours("2606:2800:21f:cb07:6820:80da:af6b:8b2c")
        inside = Egress(wire, private=True)                 # a network inside an organisation
        inside.look_up = lookup
        assert await inside.connect_tcp("lan.example", 80) == "connected"
        for host in ("evil.example", "meta.example"):
            with pytest.raises(httpcore.ConnectError):
                await inside.connect_tcp(host, 80)
    asyncio.run(scenario())


def test_names_that_nobody_answers_for_do_not_hold_up_the_others():
    """Looking up a name takes a thread. Twenty names whose server never answers, and after them the one of the bank."""
    import httpcore  # noqa: PLC0415

    class Wire:
        async def connect_tcp(self, host, port, **kw):
            await asyncio.get_running_loop().run_in_executor(None, time.sleep, 0)       # (the bank's name is looked up by the system's own threads)
            return host

    async def scenario():
        gate = threading.Event()
        guard = Egress(Wire(), named=["https://bank.example"])
        guard.look_up = lambda host, port: gate.wait(20) and []
        try:
            strangers = [asyncio.create_task(guard.connect_tcp(f"x{i}.example", 443, timeout=0.3)) for i in range(20)]
            await asyncio.sleep(0.05)
            assert await asyncio.wait_for(guard.connect_tcp("bank.example", 443), 2) == "bank.example"
            assert {type(e) for e in await asyncio.gather(*strangers, return_exceptions=True)} == {httpcore.ConnectTimeout}
        finally:
            gate.set()
    asyncio.run(scenario())


def test_a_round_does_not_wait_for_every_stranger_as_long_as_for_the_first():
    """Dozens of strangers that never answer. Each may take its time, and all of them together may not: else a round of a node would
    last for hours, whoever has them in it. And nobody is marked for it: it may be somebody else who says that they are there."""
    async def scenario():
        async def never(scope, receive, send):
            if scope["path"] == "/slow":
                await asyncio.sleep(3600)
            await send({"type": "http.response.start", "status": 200, "headers": []})
            await send({"type": "http.response.body", "body": b"{}"})
        client = A2AClient(httpx.AsyncClient(transport=httpx.ASGITransport(app=never)))
        client.deadline_s = 0.2
        client.keep_for(["http://bank.example"], client.http)

        async def ask(url) -> float:
            t0 = time.monotonic()
            with contextlib.suppress(httpx.ReadTimeout):
                await client._request("GET", url)
            return time.monotonic() - t0

        async def a_round() -> list[float]:
            ROUND.set(Patience())
            await asyncio.gather(*(ask(f"http://x{i}.example/slow") for i in range(30)))      # (thirty at a time are waited for once)
            took = [await ask(f"http://x{i}.example/slow") for i in range(25)]
            assert await ask("http://bank.example/slow") > 0.19       # its own bank gets all the time there is
            assert await ask("http://x0.example/quick") < 0.12 and (await client._request("GET", "http://x0.example/quick")) == b"{}"
            return took
        for _ in range(2):          # every round begins anew
            took = await asyncio.create_task(a_round())
            assert all(t > 0.19 for t in took[:8]) and all(t < 0.12 for t in took[10:]), took
        assert ROUND.get() is None and await ask("http://x0.example/slow") > 0.19      # what is done outside of a round does not count
        await client.aclose()
    asyncio.run(scenario())


def test_every_tick_has_patience_of_its_own_and_what_others_ask_for_is_no_part_of_it(tmp_path):
    async def scenario():
        node = Node(parse_config({"agent": {"name": "bank", "role": "bank", "port": free_ports(1)[0], "state_dir": "bank", "tick_seconds": 0}}, base_dir=tmp_path))
        ticks, asked = [], []
        try:
            await node.start()
            answer = node.agent.handlers["agora.hello"]

            async def upkeep():
                ticks.append(ROUND.get())
                await node.agent.send(node.agent.rpc_url, {"type": "agora.hello", "from": node.agent.did})       # (somebody else, while it is at it)

            async def hello(ctx, data, handle):
                asked.append(ROUND.get())
                return await answer(ctx, data, handle)
            node.agent.upkeep, node.agent.handlers["agora.hello"] = upkeep, hello
            await node.tick()
            await node.tick()
        finally:
            await node.close()
        one, other = ticks
        assert isinstance(one, Patience) and isinstance(other, Patience) and one is not other
        assert asked == [None, None] and one.waited >= 0
    asyncio.run(scenario())


def test_a_thousand_names_for_one_machine_are_one_machine(tmp_path):
    """A name costs nothing, and all of them can lead to the same address: whoever told machines apart by name would soon know
    nobody but the thousand agents of one."""
    async def scenario():
        node = Node(parse_config({"agent": {"name": "bank", "role": "bank", "port": 1, "state_dir": "bank", "public_url": "https://bank.example"}},
                                 base_dir=tmp_path))
        node.open(st.load_or_create_identity(node.state_dir, with_principal=False), Services())
        agent = node.agent
        assert agent.max_peers_per_host == 4
        far = {"honest.example": "198.51.100.7", "six.example": "2606:4700:1:2::1", "sixty.example": "2606:4700:1:2::99", "wrapped.example": "64:ff9b::c633:6407"}
        for host in ["honest.example", "six.example"] + [f"x{i}.example" for i in range(50)] + ["sixty.example", "wrapped.example"]:
            agent._add_peer(Peer(f"did:key:{host}", f"https://{host}", f"https://{host}/a2a", [], host, machine=machine_at(far.get(host, "93.184.216.34"))))
        names = {p.name for p in agent.peers.values()}
        assert set(far) <= names and len(names) == len(far) + 4, names
        assert machine_at("2606:4700:1:2::1") == machine_at("2606:4700:1:2::99") == "2606:4700:1:2::/64"
        assert machine_at("64:ff9b::c633:6407") == machine_at("198.51.100.7") == "198.51.100.7"
        await node.close()
    asyncio.run(scenario())


def test_a_machine_is_where_the_card_came_from_whatever_the_name_leads_to_later():
    """(5th verification, M2.) A stranger's name server says its own address first and that of an honest shop afterwards. Its agents counted
    as living on the shop's machine then, and as there may be four of one machine, the shop went for one of them, sooner or later."""
    async def scenario():
        ours, theirs = "127.0.0.2", "127.0.0.3"                     # (all of 127/8 is this machine, so a test can have several addresses)
        shop, evil = AgoraAgent("honest shop", port=1, base_url="http://honest.example"), {}

        async def ranch(scope, receive, send):
            await evil[dict(scope["headers"])[b"host"].decode().split(":")[0]].app(scope, receive, send)
        first = await serve_app(shop.app, ours, 0)
        second = await serve_app(ranch, theirs, first[2])           # (the same port, so that a name can lead to either)
        port, asked = first[2], Counter()

        def look_up(host, _):
            asked[host] += 1
            return [(2, 1, 6, "", (ours if "evil" not in host or asked[host] > 1 else theirs, port))]
        http, guard = guarded_client(ssl.create_default_context(), named=[])
        guard.may.add("none")
        guard.ours, guard.look_up = (lambda a: False), look_up
        me = AgoraAgent("me", port=2, base_url="http://me.example", http=http)
        me.carry, me.max_peers_per_host = {"coffee"}, 4
        try:
            assert (await me.discover(f"http://honest.example:{port}")).machine == ours
            for i in range(12):
                host = f"evil{i}.example"
                evil[host] = AgoraAgent(f"evil {i}", port=3, base_url=f"http://{host}:{port}")
                peer = await me.discover(f"http://{host}:{port}")
                with contextlib.suppress(Exception):                # what is said to it from now on goes to the shop's address
                    await http.get(f"http://{host}:{port}/x", headers={"connection": "close"})
                assert peer.machine == theirs
            assert shop.did in me.peers and len(me.peers) == 5
            # a card in one place and the agent in another: else forty agents of one machine could have forty addresses
            evil["web.example"] = AgoraAgent("elsewhere", port=4, base_url="http://ranch.example")
            asked["web.example"] = 0
            assert await me.discover(f"http://web.example:{port}") is None and await me.discover(f"http://web.example:{port}", pinned=True) is not None
        finally:
            for server, task, _ in (first, second):
                server.should_exit = True
                await task
            await http.aclose()
    asyncio.run(scenario())


def test_a_certificate_is_checked_against_the_name_although_the_address_is_called(tmp_path):
    certificates(tmp_path)

    async def scenario():
        server, task, port = await serve_app(hello, "127.0.0.1", 0, cert=tmp_path / "cert.pem", key=tmp_path / "key.pem")

        c, guard = guarded_client(ssl.create_default_context(cafile=str(tmp_path / "ca.pem")), named=[])
        guard.look_up = lambda host, port: [(2, 1, 6, "", ("127.0.0.1", port))]
        guard.may.add("none")                               # (the only addresses a test can have,
        guard.ours = lambda a: False                        # and they are this machine's)
        try:
            assert (await c.get(f"https://shop.example:{port}/")).status_code == 200
            with pytest.raises(httpx.ConnectError, match="(?i)certificate"):
                await c.get(f"https://other.example:{port}/")
        finally:
            await c.aclose()
            server.should_exit = True
            await task
    asyncio.run(scenario())


def test_the_guard_is_in_place_in_a_node_that_others_can_reach(tmp_path):
    async def scenario():
        hits = []

        async def inner(scope, receive, send):              # something on this machine that is nobody's business
            hits.append(scope["path"])
            await hello(scope, receive, send)
        server, task, port = await serve_app(inner, "127.0.0.1", 0)
        bank_port, shop_port = free_ports(2)
        bank = Node(parse_config({"agent": {"name": "bank", "role": "bank", "port": bank_port, "state_dir": "bank"}}, base_dir=tmp_path))
        shop = Node(parse_config({"agent": {"name": "shop", "role": "escrow", "port": shop_port, "state_dir": "shop", "tick_seconds": 0,
                                            "public_url": "https://escrow.example.org"},
                                  "services": {"bank": f"http://127.0.0.1:{bank_port}"}}, base_dir=tmp_path))
        try:
            await bank.start()
            await shop.start()                              # its own bank is on this machine, and it says so in the configuration
            assert shop.services.bank.did == bank.agent.did and not shop.cfg.is_local and bank.cfg.is_local
            for url in (f"http://127.0.0.1:{port}", f"http://localhost:{port}"):
                assert await shop.agent.discover(url) is None
            with pytest.raises(httpx.HTTPError):
                await shop.agent.send(f"http://127.0.0.1:{port}/containers/create", {"type": "agora.hello"})
            assert hits == [] and (await shop.state_view())["addressesNotCalled"] == 3
            assert await bank.agent.discover(f"http://127.0.0.1:{port}") is None and hits      # a network on one machine calls anybody on it
        finally:
            await shop.close()
            await bank.close()
            server.should_exit = True
            await task
    asyncio.run(scenario())


def test_a_flood_of_strangers_does_not_push_a_customer_out_of_the_table():
    async def scenario(w):
        shop = shop_of(w)
        shop.max_open_total = 3
        alice, bob = w.person("alice", ["coffee"], funds=300.0), w.person("bob", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"      # a customer from now on
        mine = await alice._negotiate(cand(tok), 40.0)
        assert mine["status"] == "agreed"
        for i in range(4):                                                                  # strangers: names are free
            clock.get_clock().advance(1)
            bob.key = KeyPair.from_seed(f"mask{i}")
            bob.did = bob.key.did
            await bob._negotiate(cand(tok), 40.0)
        assert len(shop.negotiations) == 3 and any(n["buyer"] == alice.did for n in shop.negotiations.values())
        assert (await alice._settle(mine))["status"] == "completed"
    run(scenario)


# --------------------------------------------------------------------------- HTTPS


def certificates(tmp):
    """A small CA and a certificate for 127.0.0.1 and shop.example."""
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.x509.oid import NameOID

    now = datetime.datetime.now(datetime.timezone.utc)
    ca_key, key = ec.generate_private_key(ec.SECP256R1()), ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "agora test CA")])

    def build(subject, issuer, pub, signer, ca, *more):
        b = (x509.CertificateBuilder().subject_name(subject).issuer_name(issuer).public_key(pub)
             .serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1))
             .not_valid_after(now + datetime.timedelta(days=2))
             .add_extension(x509.BasicConstraints(ca=ca, path_length=None), critical=True)
             .add_extension(x509.SubjectKeyIdentifier.from_public_key(pub), critical=False)
             .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()), critical=False))
        if ca:
            b = b.add_extension(x509.KeyUsage(True, False, False, False, False, True, True, False, False), critical=True)
        for ext in more:
            b = b.add_extension(ext, critical=False)
        return b.sign(signer, hashes.SHA256()).public_bytes(serialization.Encoding.PEM)
    (tmp / "ca.pem").write_bytes(build(name, name, ca_key.public_key(), ca_key, True))
    host = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "node")])
    (tmp / "cert.pem").write_bytes(build(host, name, key.public_key(), ca_key, False,
                                         x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address("127.0.0.1")),
                                                                      x509.DNSName("shop.example")])))
    (tmp / "key.pem").write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                                    serialization.NoEncryption()))


def test_nodes_talk_over_https_with_their_own_ca(tmp_path):
    certificates(tmp_path)
    a, b = free_ports(2)
    tls = {"cert": "cert.pem", "key": "key.pem", "ca": "ca.pem"}

    def bank(name, port, **more):
        return parse_config({"agent": {"name": name, "role": "bank", "port": port, "state_dir": name, "tick_seconds": 0,
                                       "bootstrap": [f"https://127.0.0.1:{a}"] if port != a else []}, "tls": tls, **more}, base_dir=tmp_path)

    async def scenario():
        one, two = Node(bank("one", a)), Node(bank("two", b))
        try:
            await one.start()
            await two.start()
            assert one.agent.base_url == f"https://127.0.0.1:{a}" and one.agent.did in two.agent.peers
            assert two.agent.peers[one.agent.did].rpc_url.startswith("https://")
            async with httpx.AsyncClient(trust_env=False) as stranger:          # who does not know the CA does not trust it
                with pytest.raises(httpx.ConnectError):
                    await stranger.get(f"https://127.0.0.1:{a}/.well-known/agent-card.json")
            async with httpx.AsyncClient(trust_env=False) as plain:
                with pytest.raises(httpx.HTTPError):
                    await plain.get(f"http://127.0.0.1:{a}/.well-known/agent-card.json")
        finally:
            await two.close()
            await one.close()
    asyncio.run(scenario())


def test_a_public_address_needs_tls_or_a_proxy_or_a_decision(tmp_path):
    base = {"name": "b", "role": "bank", "port": 9001, "state_dir": "s"}
    with pytest.raises(ConfigError, match=r"agent\.host: 10\.0\.0\.5 can be reached by others"):
        parse_config({"agent": {**base, "host": "10.0.0.5"}})
    assert parse_config({"agent": {**base, "host": "10.0.0.5", "allow_plain_http": True}}).base_url == "http://10.0.0.5:9001"
    with pytest.raises(ConfigError, match=r"agent\.public_url: is required"):      # nobody can be told to call 0.0.0.0
        parse_config({"agent": {**base, "host": "0.0.0.0", "allow_plain_http": True}})
    with pytest.raises(ConfigError, match=r"agent\.host: shop\.example\.org can be reached by others"):
        parse_config({"agent": {**base, "host": "0.0.0.0", "public_url": "http://shop.example.org"}})
    cfg = parse_config({"agent": {**base, "host": "0.0.0.0", "public_url": "https://shop.example.org/"}})
    assert cfg.base_url == "https://shop.example.org" and not cfg.is_local
    with pytest.raises(ConfigError, match=r"shop\.example\.org can be reached by others"):     # a proxy, and no TLS there either
        parse_config({"agent": {**base, "public_url": "http://shop.example.org"}})
    assert not parse_config({"agent": {**base, "public_url": "https://shop.example.org"}}).is_local
    with pytest.raises(ConfigError, match=r"tls\.key: a certificate and its key go together"):
        (tmp_path / "c.pem").write_text("x")
        parse_config({"agent": base, "tls": {"cert": "c.pem"}}, base_dir=tmp_path)
    with pytest.raises(ConfigError, match=r"tls\.ca: no such file"):
        parse_config({"agent": base, "tls": {"ca": "nowhere.pem"}}, base_dir=tmp_path)
    with pytest.raises(ConfigError, match=r"limits\.burst"):
        parse_config({"agent": base, "limits": {"burst": 0}})
    # the carrier looks for its escrows and does not wait for them: they are waiting for it
    carrier = parse_config({"agent": {**base, "role": "logistics"}, "services": {"escrows": ["http://127.0.0.1:1"]}})
    assert carrier.services.escrows == [] and carrier.bootstrap == ["http://127.0.0.1:1"]


def test_an_answer_that_is_too_large_is_not_read():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        alice.client.max_response = 2000
        with pytest.raises(Exception, match="larger than 2000 bytes"):
            await alice.client.fetch_card(shop.base_url)
        alice.client.max_response = 1_000_000
        assert (await alice.client.fetch_card(shop.base_url))["name"].endswith("shop")
    run(scenario)


def test_an_answer_that_comes_a_byte_at_a_time_is_not_waited_for(tmp_path):
    """The patience of the HTTP client begins again with every byte. A stranger that sends one every few seconds could hold up an
    agent's whole round for good, and with enough such answers on their way it could not reach its bank either."""
    async def scenario():
        async def drip(reader, writer):
            with contextlib.suppress(ConnectionError, asyncio.IncompleteReadError):
                await reader.readuntil(b"\r\n\r\n")
                writer.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: 1000000\r\n\r\n")
                while True:
                    writer.write(b" ")
                    await writer.drain()
                    await asyncio.sleep(0.05)
        slow = await asyncio.start_server(drip, "127.0.0.1", 0)
        stranger = f"http://127.0.0.1:{slow.sockets[0].getsockname()[1]}/a2a"
        bank_port, shop_port = free_ports(2)
        bank = Node(parse_config({"agent": {"name": "bank", "role": "bank", "port": bank_port, "state_dir": "bank"}}, base_dir=tmp_path))
        shop = Node(parse_config({"agent": {"name": "shop", "role": "escrow", "port": shop_port, "state_dir": "shop"}, "limits": {"answer_seconds": 5},
                                  "services": {"bank": f"http://127.0.0.1:{bank_port}"}}, base_dir=tmp_path))
        held = []
        try:
            await bank.start()
            await shop.start()
            client, hello = shop.agent.client, {"type": "agora.hello", "from": shop.agent.did}
            assert (client.deadline_s, bank.agent.client.deadline_s) == (5, 60)
            client.deadline_s, t0 = 0.5, time.monotonic()
            with pytest.raises(httpx.ReadTimeout, match="no complete answer within 0.5"):
                await shop.agent.send(stranger, hello)
            assert time.monotonic() - t0 < 2
            client.deadline_s = 20
            held = [asyncio.create_task(shop.agent.send(stranger, hello)) for _ in range(80)]        # more than there are connections for strangers
            await asyncio.sleep(0.5)
            answer = await asyncio.wait_for(shop.agent.send(shop.services.bank.rpc_url, hello), 3)
            assert shop.agent.status_data(answer, "agora.hello.reply")["did"] == bank.agent.did
        finally:
            for t in held:
                t.cancel()
            await asyncio.gather(*held, return_exceptions=True)
            await shop.close()
            await bank.close()
            slow.close()
    asyncio.run(scenario())


# --------------------------------------------------------------------------- by its words


@pytest.mark.parametrize("text, category, title, enough", [
    ("jasmine tea", "tea", "Jasmine pearls, 150 g", True), ("jasmine tea", "tea", "Tieguanyin oolong, 250 g", False),
    ("I need some coffee please", "coffee", "House blend", True), ("espresso beans for the office", "coffee", "single-origin espresso bean", True),
    ("找一个茉莉花茶", "tea", "茉莉龙珠 150 克", True), ("找一个茉莉花茶", "tea", "铁观音 250 克", False), ("想要咖啡豆", "coffee", "云南咖啡豆 1 公斤", True)])
def test_a_request_is_met_by_its_words(text, category, title, enough):
    need = Need(text=text, kind=PHYSICAL, category=category, max_price=20.0)
    offer = {"title": title, "description": "", "category": category, "tags": [category]}
    assert (words_found(need, offer) >= 1 / 3) is enough, points_asked(text)


def test_what_is_only_close_is_shown_and_not_bought():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", [], funds=300.0)
        alice.profile.exact_words = True
        alice.principal = HumanPrincipal()
        await w.up()
        oolong, _ = make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title="Tieguanyin oolong", description="tea from Anxi",
                               category="coffee", tags=["tea"], price=18.0, inventory=5, ship_regions=["SG"])
        await alice.ingest([oolong])
        need = alice.profile.add_need(text="jasmine", kind=PHYSICAL, category="coffee", max_price=20.0)
        rep = await alice.step()
        assert rep["purchases"] == [] and need.is_open()
        (w1,) = alice.unseen.values()
        assert w1["near"] and w1["need"] == need.need_id and not alice.awaits_look(need.need_id)      # it goes on looking
        alice.profile.exact_words = False                                                             # any of that kind will do
        alice.memory.decided._items.clear()
        assert [d.action for d in await alice.brain.decide(alice, {"now": clock.now(), "items": [cand(oolong)]})].count("buy") == 1
    run(scenario)


# --------------------------------------------------------------------------- someone who has to be asked


def human(w, name="alice", **kw):
    a = w.person(name, ["coffee"], funds=300.0, **kw)
    a.principal = HumanPrincipal()
    return a


def test_what_was_let_through_waits_for_the_person_and_so_does_the_money():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        tok = await shop.produce("coffee")
        await alice.share_card()
        await w.gossip()
        await shop.step()
        rep = await alice.step()
        (oid,) = alice.unseen
        assert rep["decisions"]["accept"] == 1 and alice.profile.evidence == {}              # nobody has looked: nothing is learned
        assert await alice.reacted("no-such-offer", Reaction()) is None
        rep = await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=40.0))
        (deal,) = rep["purchases"]
        eid = deal["escrowId"]
        assert deal["status"] == "delivered" and alice.unseen == {} and w.escrow.contracts[eid]["status"] == "funded"
        assert await alice.follow_up_orders() == [] and w.bank.balances[shop.did] == 0.0      # no word yet: it stays where it is
        # she sends it back: the money returns, the goods too, and the agent knows what to think of the seller
        ((_, out),) = await alice.judge(eid, False)
        await shop.follow_up_orders()
        assert out["status"] == "refunded" and w.bank.balances[alice.principal_did] == 300.0 and shelf(shop).inventory == 20
        # a need is bought for without asking again; she keeps this one and says so
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        alice.memory.producers.clear()
        alice.memory.unsafe._items.clear()
        await alice.ingest([await shop.produce("coffee")])
        await alice.step()
        (eid,) = alice.open_orders
        assert need.status == "pending"
        with pytest.raises(Exception, match="no open order"):
            await alice.judge("other", True)
        ((_, out),) = await alice.judge(eid, True, 3)
        assert out["status"] == "completed" and out["rating"] == 3 and need.status == "satisfied" and w.bank.balances[shop.did] > 0
        assert tok
    run(scenario)


def test_what_waits_for_a_look_is_what_is_on_sale_now_and_nothing_that_was_bought():
    """The person looks in the evening. What the shop has made cheaper since the morning is there at the new price (and
    can be had although the first offer has run out by then); what the agent has bought for a request meanwhile is not
    there to be bought again."""
    async def scenario(w):
        shop, other, alice = shop_of(w), shop_of(w, "other"), human(w)
        await w.up()
        await alice.ingest([await shop.produce("coffee")])
        await alice.step()
        (oid,) = alice.unseen
        clock.get_clock().advance(40 * 3600.0)
        assert await shop.markdown("coffee") == 1
        tok, cheap = next(iter(shop.offer_of_sku.values()))
        await alice.ingest([tok])
        clock.get_clock().advance(10 * 3600.0)
        node = SimpleNamespace(library=lambda n: [])
        (shown,) = buyers_view(alice, node)["inbox"]
        assert shown["offerId"] == oid and shown["price"] == cheap["price"]["amount"] < 30.0 and not shown["expired"]
        (deal,) = (await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=40.0)))["purchases"]
        assert deal["status"] == "delivered" and deal["offerId"] == cheap["offerId"] and deal["amount"] <= cheap["price"]["amount"]
        await alice.judge(deal["escrowId"], True)
        shelf(shop).inventory = 0
        # one from another shop waits, and then she asks for coffee: her agent buys that one
        tok = await other.produce("coffee")
        await alice.ingest([tok])
        clock.get_clock().advance(3600.0)
        await alice.step()
        assert len(alice.unseen) == 1
        alice.profile.add_need(text=verify_offer(tok)["title"], kind=PHYSICAL, category="coffee", max_price=40.0)
        rep = await alice.step()
        assert [d["offerId"] for d in rep["purchases"]] == [verify_offer(tok)["offerId"]] and not alice.unseen
        assert [a["title"] for a in buyers_view(alice, node)["arrived"]] == [verify_offer(tok)["title"]]
    run(scenario)


def test_if_the_person_says_nothing_goods_count_as_fine_before_the_seller_has_to_claim():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        await alice.ingest([await shop.produce("coffee")])
        await alice.step()
        assert need.status == "pending"
        clock.get_clock().advance(alice.confirm_within_s - 60)
        await alice.step()
        assert need.status == "pending"
        clock.get_clock().advance(120)
        rep = await alice.step()
        assert need.status == "satisfied" and [o["status"] for o in rep["purchases"]] == ["completed"]
        assert alice.confirm_within_s < w.escrow.claim_after_s and "orders_claimed" not in shop.metrics.counters
    run(scenario)


def test_the_same_text_in_a_new_offer_is_no_news_and_a_day_has_only_so_much_attention():
    async def scenario(w):
        alice = human(w)
        alice.profile.attention_per_day = 3
        await w.up()

        def note(i, text, who="press"):
            tok, offer = make_offer(KeyPair.from_seed(who), producer_url="http://127.0.0.1:1/a2a", kind=INFORMATION, title=f"note {i}",
                                    description="d", category="coffee", tags=["coffee"], price=0.0, content=text)
            return Candidate(offer["offerId"], tok, offer, "cold")

        async def comes_in(*items):
            alice.queue.extend(items)
            return await alice.step()
        await comes_in(note(1, "yields are up"))
        assert len(alice.unseen) == 1
        rep = await comes_in(note(2, "yields are up"), note(3, "yields are up", "copycat"))   # new offer, new title, another seller
        assert len(alice.unseen) == 1 and rep["reasons"]["duplicate"] == 2
        for k in range(4):
            await comes_in(*[note(i, f"something new {i}", f"press{i}") for i in range(10 * k + 10, 10 * k + 14)])
        assert len(alice.unseen) == 3                                                          # three a day, however many ticks
        clock.get_clock().advance(DAY + 1)
        await comes_in(*[note(i, f"news {i}", f"press{i}") for i in range(60, 66)])
        assert len(alice.unseen) == 6
    run(scenario)


# --------------------------------------------------------------------------- the page


def test_the_page_runs_its_own_script_only_and_needs_the_token():
    page = Page(None)
    script = re.search(r"<script>(.*?)</script>", page.html, re.S).group(1)
    assert page.html.count("<script") == 1 and "script-src 'sha256-" in page.policy and "unsafe-eval" not in page.policy
    assert "default-src 'none'" in page.policy and "connect-src 'self'" in page.policy and "frame-ancestors 'none'" in page.policy
    # text of others can only become text: no way to turn a string into markup or code is used anywhere
    for word in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function", "srcdoc", "javascript:"):
        assert word not in script
    assert not re.search(r"\son[a-z]+=", page.html.replace(script, ""))
    words = script[script.index("const WORDS"): script.index("let current")]
    keys = {lang: set(re.findall(r'(?:^|[,{\s])"?([a-zA-Z_-]+)"?: "', words[words.index(f"  {lang}: {{"):].split("\n  },")[0])) for lang in ("en", "zh")}
    assert keys["en"] == keys["zh"] and len(keys["en"]) > 100                                  # both languages say everything
    used = set(re.findall(r'\bt\("([a-zA-Z_-]+)"', script)) - {"why"}
    assert used <= keys["en"], used - keys["en"]


def test_everything_the_page_can_do(tmp_path):
    async def scenario():
        names = ["bank", "carrier", "escrow", "shop", "mei", "alice"]
        ports = dict(zip(names, free_ports(len(names))))
        url = {n: f"http://127.0.0.1:{p}" for n, p in ports.items()}
        svc = {"bank": url["bank"], "escrows": [url["escrow"]], "logistics": url["carrier"]}
        pd = {n: KeyPair.from_seed(st.load_or_create_identity(tmp_path / n, with_principal=True)["principal_seed"]).did
              for n in ("shop", "mei", "alice")}
        evil = "<img src=x onerror=alert(1)> tea"
        social = {"adult": True, "seeking": ["friends"], "languages": ["en"], "tags": ["hiking"], "min_match": 0.3}

        def cfg(n, role, **t):
            return parse_config({"agent": {"name": n, "role": role, "port": ports[n], "state_dir": n, "tick_seconds": 0,
                                           "bootstrap": [url["bank"], url["escrow"], url["carrier"]]}, **t}, base_dir=tmp_path)
        buy = {"region": "SG", "likes": {"tea": 0.9}, "use_evidence": False, "trial_hours": 0, "info_price_max": 6.0}
        nodes = {c.name: Node(c) for c in (
            cfg("bank", "bank", bank={"account": [{"did": d, "balance": 200.0} for d in pd.values()]}),
            cfg("carrier", "logistics", services={"escrows": [url["escrow"]]}),
            cfg("escrow", "escrow", services={"bank": url["bank"], "logistics": url["carrier"]}),
            cfg("shop", "producer", services=svc, sell={"regions": ["SG"], "capability": [
                {"category": "tea", "kind": "physical", "unit_cost": 6.0, "base_price": 15.0},
                {"category": "news", "kind": "information", "unit_cost": 0.0, "base_price": 3.0, "paid_only": True}],
                "product": [{"category": "tea", "title": evil, "inventory": 5},
                            {"category": "news", "title": "harvest report", "content": "yields are up", "teaser": "how much rain fell"}]}),
            cfg("mei", "consumer", services=svc, buy={**buy, "social": {**social, "about": "walks a lot", "contact": {"email": "mei@example.org"}}}),
            cfg("alice", "consumer", services=svc, principal={"mode": "human"},
                buy={**buy, "dislikes": ["sports"], "social": {**social, "about": "new in town", "contact": {"email": "alice@example.org"}}}))}
        a = nodes["alice"]
        try:
            for n in nodes.values():
                await n.start()

            async def ticks(k=1):
                for _ in range(k):
                    for n in nodes.values():
                        await n.tick()
            await ticks(3)
            async with httpx.AsyncClient(base_url=a.local_url, trust_env=False) as c:
                r = await c.get("/local/ui")
                assert r.status_code == 200 and a.token not in r.text and "script-src 'sha256-" in r.headers["content-security-policy"]
                for path in ("need", "react", "judge", "complain", "person", "invite", "join", "taste", "unblock", "offer", "need/cancel"):
                    assert (await c.post(f"/local/{path}", json={})).status_code == 401
                c.headers["authorization"] = f"Bearer {a.token}"

                async def do(path, code=200, **body):
                    r = await c.post(f"/local/{path}", json=body)
                    assert r.status_code == code, (path, r.status_code, r.text)
                    return r.json()

                async def see():
                    r = await c.get("/local/state")
                    assert a.token not in r.text and json.loads((a.state_dir / st.IDENTITY).read_text())["agent_seed"] not in r.text
                    return r.json()["principal"]
                p = await see()
                (tea,) = p["inbox"]
                assert tea["title"] == evil and tea["producerName"] == "shop" and tea["why"] == ["like", "tea"] and p["mode"] == "human"
                assert "price" in (await do("react", 400, offerId=tea["offerId"], what="buy", maxPrice="free"))["error"]
                await do("react", 400, offerId=tea["offerId"], what="dance")
                await do("react", 409, offerId="gone", what="like")
                bought = (await do("react", offerId=tea["offerId"], what="buy", maxPrice=15.0))["purchases"]
                assert [x["status"] for x in bought] == ["delivered"] and (await see())["inbox"] == []
                (box,) = (await see())["arrived"]
                await do("judge", 400, escrowId=box["escrowId"])
                await do("judge", 409, escrowId="other", ok=True)
                assert (await do("judge", escrowId=box["escrowId"], ok=True, rating=4))["status"] == "completed"
                # information: bought for a request, and kept where she can read it
                need = await do("need", 201, text="harvest report", kind="information", category="news", max_price=4.0)
                other = await do("need", 201, text="a kettle", kind="physical", category="kettles", max_price=30.0)
                assert (await do("need/cancel", id=other["need"]["id"]))["need"]["status"] == "expired"
                await ticks(2)
                p = await see()
                assert [(b["title"], b["content"]) for b in p["library"]] == [("harvest report", "yields are up")] and need["need"]["id"]
                deals = {d["title"]: d for d in (await c.get("/local/state")).json()["purchases"]}
                assert deals["harvest report"]["status"] == "completed" and deals[evil]["status"] == "completed" and len(deals) == 2
                assert (await do("complain", escrowId=deals["harvest report"]["escrowId"], reason="old news"))["noted"] is True
                assert nodes["escrow"].agent.books[nodes["shop"].agent.did]["complaints"] and (await see())["blocked"]
                assert (await do("unblock", did=nodes["shop"].agent.did))["blocked"] == []
                # what the agent goes by
                assert (await do("taste", category="kites", like=0.7))["likes"]["kites"] == 0.7
                assert "golf" in (await do("taste", category="golf", avoid=True))["dislikes"]
                assert (await do("taste", category="sports"))["dislikes"] == ["golf"]      # taken back
                await do("taste", 400, category="kites", like=7)
                # people: found by the agent, asked by her, and only a yes on both sides connects them
                for _ in range(4):
                    await ticks()
                    if (await see())["people"]["suggestions"]:
                        break
                (mei,) = (await see())["people"]["suggestions"]
                assert mei["about"] == "walks a lot" and "email" not in json.dumps(mei)
                await do("person", 400, did=mei["did"])
                assert (await do("person", did=mei["did"], yes=True, note="Sunday walk?"))["asked"] is True
                m = nodes["mei"]
                async with httpx.AsyncClient(base_url=m.local_url, trust_env=False, headers={"authorization": f"Bearer {m.token}"}) as c2:
                    (req,) = (await c2.get("/local/state")).json()["principal"]["people"]["requests"]
                    assert req["note"] == "Sunday walk?" and (await see())["people"]["contacts"] == []
                    assert (await c2.post("/local/person", json={"request": req["request"], "yes": True})).json()["friends"] is True
                    assert (await see())["people"]["contacts"] == [{"did": m.agent.did, "details": {"email": "mei@example.org"}}]
                    await do("person", did=m.agent.did, block=True)
                    assert (await see())["people"]["contacts"] == [] and (await see())["friends"] == []
                    inv = (await c2.post("/local/invite", json={})).json()["invite"]
                assert (await do("join", invite=inv[:40] + "\n" + inv[40:]))["friends"] is True   # (line breaks from a chat window)
                assert [f["did"] for f in (await see())["friends"]] == [m.agent.did]
                await do("join", 400, invite="  ")
                await do("offer", 409, category="tea")
        finally:
            for n in reversed(list(nodes.values())):
                await n.close()
        # all of it is there after a restart
        b = Node(a.cfg)
        b.open(st.load_or_create_identity(b.state_dir, with_principal=True), a.services)
        assert set(b.agent.friends) == {nodes["mei"].agent.did} and len(b.library(9)) == 1
        assert b.agent.profile.dislikes == {"golf"} and b.agent.profile.likes["kites"] == 0.7 and "kites" in b.agent.profile.stated_likes
        b.journal.close()
        b.ahead.close()
    asyncio.run(scenario())


def test_settings_for_a_person_and_for_meeting_people():
    d = doc("consumer")
    assert parse_config(d).buy.attention_per_day is None and parse_config(d).buy.exact_words
    cfg = parse_config({**d, "principal": {"mode": "human", "confirm_within_hours": 24}})
    assert cfg.buy.attention_per_day == 12 and cfg.principal.confirm_within_hours == 24
    with pytest.raises(ConfigError, match="confirm_within_hours"):      # the seller may claim the money after 72
        parse_config({**d, "principal": {"mode": "human", "confirm_within_hours": 90}})
    for social, field in (({}, r"buy\.social\.adult"), ({"adult": True, "seeking": ["romance"]}, r"buy\.social\.seeking"),
                          ({"adult": True, "contact": {"email": 5}}, r"buy\.social\.contact"), ({"adult": True, "abuot": "x"}, r"buy\.social\.abuot")):
        with pytest.raises(ConfigError, match=field):
            parse_config({**d, "buy": {**d["buy"], "social": social}})
    ok = parse_config({**d, "buy": {**d["buy"], "social": {"adult": True, "contact": {"email": "a@example.org"}}}})
    assert ok.buy.social.contact == {"email": "a@example.org"} and ok.buy.social.seeking == ("friends",)


# --------------------------------------------------------------------------- a model


def test_settings_for_a_model(monkeypatch):
    d = doc("consumer")
    model = {"base_url": "http://127.0.0.1:8000/v1", "name": "m"}
    assert parse_config(d).model is None and parse_config({**d, "model": model}).model.calls_per_day == 200
    away = {**model, "base_url": "http://10.0.0.8:8000/v1"}
    with pytest.raises(ConfigError, match=r"model\.base_url.*in the clear"):
        parse_config({**d, "model": away})
    assert parse_config({**d, "model": {**away, "allow_plain_http": True}}).model.base_url == away["base_url"]
    monkeypatch.delenv("NO_SUCH_KEY", raising=False)
    with pytest.raises(ConfigError, match=r"model\.api_key_env.*NO_SUCH_KEY"):
        parse_config({**d, "model": {**model, "api_key_env": "NO_SUCH_KEY"}})
    with pytest.raises(ConfigError, match=r"model\.api_key: unknown key"):       # the key itself does not go in the file
        parse_config({**d, "model": {**model, "api_key": "sk-1"}})
    with pytest.raises(ConfigError, match="not for a model"):
        parse_config({**doc("bank"), "model": model})


def test_a_node_whose_agent_asks_a_model(tmp_path, monkeypatch):
    monkeypatch.setenv("TEST_MODEL_KEY", "sk-very-secret")

    async def scenario():
        mock, keys = MockLLM(seed=1), set()

        async def app(scope, receive, send):
            keys.update(v for k, v in scope["headers"] if k == b"authorization")
            await mock.app(scope, receive, send)
        server, task, port = await serve_app(app, "127.0.0.1", 0)
        names = ["bank", "carrier", "escrow", "shop", "alice"]
        ports = dict(zip(names, free_ports(len(names))))
        url = {n: f"http://127.0.0.1:{p}" for n, p in ports.items()}
        svc = {"bank": url["bank"], "escrows": [url["escrow"]], "logistics": url["carrier"]}
        pd = {n: KeyPair.from_seed(st.load_or_create_identity(tmp_path / n, with_principal=True)["principal_seed"]).did for n in ("shop", "alice")}
        model = {"base_url": f"http://127.0.0.1:{port}/v1", "name": "mock", "api_key_env": "TEST_MODEL_KEY", "record": True, "decides": True}

        def cfg(n, role, **t):
            return parse_config({"agent": {"name": n, "role": role, "port": ports[n], "state_dir": n, "tick_seconds": 0,
                                           "bootstrap": [url["bank"], url["escrow"], url["carrier"]]}, **t}, base_dir=tmp_path)
        nodes = [Node(c) for c in (
            cfg("bank", "bank", bank={"account": [{"did": d, "balance": 200.0} for d in pd.values()]}),
            cfg("carrier", "logistics", services={"escrows": [url["escrow"]]}),
            cfg("escrow", "escrow", services={"bank": url["bank"], "logistics": url["carrier"]}),
            cfg("shop", "producer", services=svc, model=model, sell={"regions": ["SG"], "capability": [
                {"category": "tea", "kind": "physical", "unit_cost": 6.0, "base_price": 15.0}],
                "product": [{"category": "tea", "title": "oolong tea", "inventory": 5}]}),
            cfg("alice", "consumer", services=svc, model=model, buy={
                "region": "SG", "likes": {"tea": 0.9}, "use_evidence": False, "trial_hours": 0,
                "need": [{"text": "oolong tea", "kind": "physical", "category": "tea", "max_price": 20.0}]}))]
        shop, alice = nodes[-2], nodes[-1]
        try:
            for n in nodes:
                await n.start()
            for _ in range(3):
                for n in nodes:
                    await n.tick()
            view = await alice.state_view()
            assert [d["status"] for d in alice.deals] == ["completed"] and view["model"]["requests"] > 0 and view["model"]["answering"]
            assert alice.agent.metrics.counters["llm_decisions"] > 0 and shop.agent.metrics.counters["llm_calls"] > 0
            assert keys == {b"Bearer sk-very-secret"} and "sk-very-secret" not in json.dumps(view, default=str)
            # the model goes away: the rules carry on
            server.should_exit = True
            await task
            alice.agent.profile.add_need(text="oolong tea", kind=PHYSICAL, category="tea", max_price=20.0)
            alice.model.client.backoff_s = shop.model.client.backoff_s = 0.0
            for _ in range(3):
                for n in nodes:
                    await n.tick()
            assert [d["status"] for d in alice.deals] == ["completed"] * 2 and alice.agent.metrics.counters["llm_fallbacks"] > 0
        finally:
            for n in reversed(nodes):
                await n.close()
        kept = [json.loads(x) for x in (alice.state_dir / st.TRAJECTORIES).read_text().splitlines()]
        assert kept and any(d["action"] == "buy" and d["kept"] and d["reward"] > 0 for r in kept for d in r["decisions"])
        assert (alice.state_dir / st.TRAJECTORIES).stat().st_mode & 0o777 == 0o600
        assert not any("sk-very-secret" in p.read_text(errors="replace") for p in tmp_path.rglob("*") if p.is_file())
    asyncio.run(scenario())
