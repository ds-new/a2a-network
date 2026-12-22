"""Whom a node on the open internet calls.

Others tell a node where to find them: in their Agent Cards, in their offers, in what they pass on about third
parties. Nothing keeps one of them from naming an address inside the node's own network (http://127.0.0.1:2375,
http://169.254.169.254/), and a node that simply called it would be their hand behind the firewall. So a node
with a public address calls public addresses, and those its owner wrote into its configuration. Its own machine is
not among them, whatever the address: what listens there may be kept from others by a firewall that a call from
the inside does not pass through.

A name is looked up once, the answer is checked, and the connection goes to the address that was checked: a name
that points somewhere else a moment later gains nothing. (Redirects are not followed anywhere.)
"""

from __future__ import annotations

import asyncio
import ipaddress
import socket
import ssl
from concurrent.futures import ThreadPoolExecutor
from typing import Iterable

try:  # httpx, or its API-compatible successor httpx2
    import httpcore  # type: ignore
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpcore2 as httpcore  # type: ignore
    import httpx2 as httpx  # type: ignore

from .client import at
from .limits import network_of

PRIVATE = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "100.64.0.0/10", "fc00::/7")]
NAT64 = ipaddress.ip_network("64:ff9b::/96")


def reach(address: str) -> str:
    """What kind of address this is: "public", "private" (an organisation's own network), or "none": this
    machine, this link, a group, or nobody at all."""
    ip = undressed(address)
    if any(ip in net for net in PRIVATE if net.version == ip.version):
        return "private"
    return "public" if ip.is_global and not ip.is_multicast else "none"


def undressed(address: str):
    """An IPv4 address in the clothes of an IPv6 address is that IPv4 address."""
    ip = ipaddress.ip_address(address.partition("%")[0])
    if ip.version == 6:
        inner = ip.ipv4_mapped or ip.sixtofour or (ip.teredo[1] if ip.teredo else None)
        if inner is None and ip in NAT64:
            inner = ipaddress.ip_address(int(ip) & 0xFFFFFFFF)
        return ip if inner is None else inner
    return ip


def ours(address: str) -> bool:
    """Is this an address of this machine?"""
    ip = undressed(address)
    # From where would it be called? Only one of our own is called from itself. (Nothing is sent.)
    # Nobody can bind to an address that is not theirs, either; except where the system has been told to allow it (hosts
    # behind keepalived or haproxy), and there it proves nothing: a node that relied on it would call nobody
    return _source_for(ip) == ip or _binds(ip) and not _binds(NOBODYS[ip.version])


NOBODYS = {4: ipaddress.ip_address("203.0.113.77"), 6: ipaddress.ip_address("2001:db8::77")}     # (for documentation)


def _udp(ip) -> socket.socket:
    return socket.socket(socket.AF_INET6 if ip.version == 6 else socket.AF_INET, socket.SOCK_DGRAM)


def _source_for(ip):
    try:
        with _udp(ip) as s:
            s.connect((str(ip), 9))
            return ipaddress.ip_address(s.getsockname()[0].partition("%")[0])
    except (OSError, ValueError):
        return None


def _binds(ip) -> bool:
    try:
        with _udp(ip) as s:
            s.bind((str(ip), 0))
    except OSError:
        return False
    return True


class Egress(httpcore.AsyncNetworkBackend):
    """Opens connections for the HTTP client, to addresses that may be called."""

    def __init__(self, inner, *, named: Iterable[str] = (), private: bool = False):
        """``named``: URLs the owner of the node wrote down; these are called wherever they are. ``private``: other
        agents may be at private addresses, too (a network inside an organisation)."""
        self.inner, self.named = inner, {at(u) for u in named}
        self.may = {"public", "private"} if private else {"public"}
        self.ours = ours
        self.refused = 0
        # looking up a name takes a thread until the answer is there, and names whose server never answers cost nothing: they
        # have threads of their own, so that they do not take up those with which the bank is looked up
        self.threads = ThreadPoolExecutor(32, thread_name_prefix="names")       # (more than can be asked for by strangers at a time)
        self.called: dict[str, str] = {}         # name -> the address it was called at last
        self.look_up = lambda host, port: socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)

    async def connect_tcp(self, host, port, timeout=None, local_address=None, socket_options=None):
        kw = dict(timeout=timeout, local_address=local_address, socket_options=socket_options)
        if (host.lower(), port) in self.named:
            return await self.inner.connect_tcp(host, port, **kw)
        try:
            found = await asyncio.wait_for(asyncio.get_running_loop().run_in_executor(self.threads, self.look_up, host, port), timeout)
        except TimeoutError as exc:
            raise httpcore.ConnectTimeout(f"{host}: nobody says what its address is") from exc
        except (OSError, UnicodeError) as exc:
            raise httpcore.ConnectError(f"{host}: no address ({exc})") from exc
        good = [a for a in dict.fromkeys(f[4][0] for f in found) if reach(a) in self.may and not self.ours(a)][:3]
        if not good:
            self.refused += 1
            raise httpcore.ConnectError(f"{host} is not an address to be called because somebody says so")
        for i, address in enumerate(good):
            try:
                stream = await self.inner.connect_tcp(address, port, **kw)
            except (httpcore.ConnectError, httpcore.ConnectTimeout):
                if i == len(good) - 1:
                    raise
                continue
            self.called.pop(host.lower(), None)
            if len(self.called) >= 10_000:
                del self.called[next(iter(self.called))]
            self.called[host.lower()] = address
            return stream

    def machine_of(self, url: str) -> str:
        """Which machine a URL leads to, as far as it has been called: names cost nothing, and all of them can lead to one."""
        host = at(url)[0]
        try:
            return network_of(str(undressed(self.called.get(host, host))), local=True)
        except ValueError:       # a name that has not been called
            return host

    async def connect_unix_socket(self, path, timeout=None, socket_options=None):
        raise httpcore.ConnectError("no agent lives in a file")

    async def sleep(self, seconds: float) -> None:
        await self.inner.sleep(seconds)


def client(verify: ssl.SSLContext, *, named: Iterable[str], private: bool = False, timeout: float = 30.0,
           connections: int = 64, idle: int = 16) -> "tuple[httpx.AsyncClient, Egress]":
    """An HTTP client that calls nobody but whom ``Egress`` lets it."""
    guard = Egress(httpcore.AnyIOBackend(), named=named, private=private)
    transport = httpx.AsyncHTTPTransport(verify=verify, trust_env=False)
    if not isinstance(getattr(transport, "_pool", None), httpcore.AsyncConnectionPool):   # better no node than one without this
        raise RuntimeError(f"httpx {httpx.__version__} keeps its connections differently: agora/a2a/egress.py has to be adapted")
    transport._pool = httpcore.AsyncConnectionPool(ssl_context=verify, max_connections=connections, max_keepalive_connections=idle,
                                                   keepalive_expiry=5.0, network_backend=guard)
    return httpx.AsyncClient(transport=transport, timeout=timeout, trust_env=False, follow_redirects=False), guard


__all__ = ["Egress", "client", "reach"]
