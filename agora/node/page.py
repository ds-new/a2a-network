"""The principal's side of a node: a page in their browser and the API behind it. Only on 127.0.0.1, and every
request but the one for the (empty) page itself needs the bearer token from the state directory.

    GET  /local/ui              the page; it gets the token from the address it was opened with (python -m agora.node --page)
    GET  /local/state           everything the page shows; no seeds, no tokens
    POST /local/need            {text, kind, category, max_price, ...}: go and get this
    POST /local/need/cancel     {id}
    POST /local/react           {offerId, what}: like | seen | no | hide | follow | share | buy (with maxPrice)
    POST /local/judge           {escrowId, ok, rating, why}: goods that arrived: keep them, or send them back; and why: not-as-described
                                (it counts against the seller) or not-wanted (they are as described)
    POST /local/complain        {escrowId, reason}: found out later that it was not what was promised
    POST /local/person          {did, yes, note} someone the agent found; {request, yes} someone who asks; {did, block: true}
    POST /local/invite, /local/join {invite}: friends who know each other already
    POST /local/taste           {category, like: 0..1} or {category, avoid: true}; {category} alone takes back what was said
    POST /local/unblock         {did}
    POST /local/ready           {escrowId}: something that was made to order is ready, sooner than was promised: it is sent now. (Or the id of something that is
                                being made for the shelf: it is on offer now)
    POST /local/cannot          {escrowId}: it cannot be made after all: its buyer has the money back, and the same thing is not offered for a month
    POST /local/offer           {category, paid?}: make a batch now; {category, title, price, ...}: something that is not in the settings,
                                {for: request}: for somebody who asked for it, who is told at once

What comes from other agents (titles, pitches, notes) is data. The page shows it as text and never as markup, and
the policy it is served with lets it run no script but its own and talk to nobody but this node.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import math
import os
import re
from pathlib import Path

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse
from starlette.routing import Route

from .. import clock
from ..agents.consumer import ConsumerAgent, Reaction
from ..agents.merchant import BEGUN, Listing, MerchantAgent
from ..crypto import SignatureError, jws_decode_unverified, loads
from ..protocol.records import NOT_AS_DESCRIBED, NOT_WANTED
from ..protocol.schema import INFORMATION, PHYSICAL, ProtocolError
from .config import ConfigError, _need, _Table

PAGE = Path(__file__).with_name("page.html")
WHAT = {"like": {"click", "favorite"}, "seen": {"click"}, "no": {"not_interested"}, "hide": {"block_author"},
        "follow": {"click", "favorite", "follow_author"}, "share": {"click", "repost"}, "buy": {"click"}}


class NoSuchThing(Exception):
    """The request is fine and there is nothing it applies to (409)."""


class Page:
    def __init__(self, node):
        self.node = node
        self.html = PAGE.read_text(encoding="utf-8")
        script = re.search(r"<script>(.*?)</script>", self.html, re.S).group(1)
        own = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.policy = (f"default-src 'none'; script-src 'sha256-{own}'; style-src 'unsafe-inline'; connect-src 'self'; "
                       "img-src data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")

    def app(self) -> Starlette:
        post = {"need": self.need, "need/cancel": self.cancel_need, "react": self.react, "judge": self.judge,
                "complain": self.complain, "person": self.person, "invite": self.invite, "join": self.join,
                "taste": self.taste, "unblock": self.unblock, "offer": self.offer, "ready": self.ready, "cannot": self.cannot}
        return Starlette(routes=[
            Route("/local/ui", self.page, methods=["GET"]),
            Route("/local/state", self._guarded(self.state, act=False), methods=["GET"]),
            *(Route(f"/local/{path}", self._guarded(fn), methods=["POST"]) for path, fn in post.items())])

    async def page(self, request: Request) -> HTMLResponse:
        return HTMLResponse(self.html, headers={"content-security-policy": self.policy, "cache-control": "no-store",
                                                "referrer-policy": "no-referrer", "x-content-type-options": "nosniff"})

    def _guarded(self, fn, *, act: bool = True):
        async def handler(request: Request) -> JSONResponse:
            token, auth = self.node.token, request.headers.get("authorization", "")
            if not (token and hmac.compare_digest(auth.encode(), f"Bearer {token}".encode())):
                return JSONResponse({"error": "missing or wrong bearer token"}, status_code=401)
            try:
                if not act:
                    return JSONResponse(await fn())
                body = await self._body(request)
                async with self.node.turn:   # not in the middle of a tick: one thing at a time, as for a person
                    out = await fn(body)
                    self.node.snapshot()
                return JSONResponse(out, status_code=201 if out.pop("_created", False) else 200)
            except (ConfigError, ProtocolError, SignatureError) as exc:
                return JSONResponse({"error": str(exc)}, status_code=400)
            except NoSuchThing as exc:
                return JSONResponse({"error": str(exc)}, status_code=409)
        return handler

    @staticmethod
    async def _body(request: Request) -> dict:
        raw = await request.body()
        if not raw:
            return {}
        try:
            body = loads(raw)
        except Exception as exc:  # noqa: BLE001
            raise ConfigError("body", "expected a JSON object") from exc
        if not isinstance(body, dict):
            raise ConfigError("body", "expected a JSON object")
        return body

    # ------------------------------------------------------------ the drives
    @property
    def buyer(self) -> ConsumerAgent:
        from .runtime import buy_face  # noqa: PLC0415
        b = buy_face(self.node.agent)
        if b is None:
            raise NoSuchThing("this node has no buy drive")
        return b

    async def state(self) -> dict:
        return await self.node.state_view()

    # ------------------------------------------------------------ what the principal says
    async def need(self, body: dict) -> dict:
        b = self.buyer
        n = _need(_Table(body, "body"))
        if n.quantity > (most := b.most_at_once(n.kind, n.category)):      # (else it would look, and bargain, and be turned away, for ever)
            raise ConfigError("quantity" if most else "category", f"your agent may order at most {most} of one thing at a time (max_quantity "
                              f"under [buy])" if most else "your agent may not order that: it buys inputs only (see [[buy.checkout_item]])")
        need = b.profile.add_need(text=n.text, kind=n.kind, category=n.category, max_price=n.max_price,
                                  quantity=n.quantity, ttl_s=n.ttl_hours * 3600, purpose=n.purpose, by=None if n.within_days is None else clock.now() + n.within_days * 86400.0)
        return {"need": {**need.brief(), "status": need.status}, "_created": True}

    async def cancel_need(self, body: dict) -> dict:
        need = next((n for n in self.buyer.profile.needs if n.need_id == body.get("id")), None)
        if need is None or need.status not in ("open", "expired"):
            raise NoSuchThing("no such need, or an order for it is under way")
        need.status = "expired"
        self.buyer.no_longer(need_id=need.need_id)
        return {"need": {**need.brief(), "status": need.status}}

    async def react(self, body: dict) -> dict:
        b, what = self.buyer, body.get("what")
        if what not in WHAT:
            raise ConfigError("body.what", f"must be one of {', '.join(WHAT)}")
        waiting = b.unseen.get(str(body.get("offerId")))
        if waiting is None:
            raise NoSuchThing("this is no longer waiting for you")
        offer = jws_decode_unverified(waiting["offer"])[1]
        price = (b.store.current(offer) or (None, offer))[1]["price"]["amount"]       # today's, which is what the page shows
        limit = body.get("maxPrice", price)
        if what == "buy" and (isinstance(limit, bool) or not isinstance(limit, (int, float)) or limit <= 0):
            raise ConfigError("body.maxPrice", f"expected a price, got {limit!r}")
        report = await b.reacted(offer["offerId"], Reaction(set(WHAT[what]), wants_buy=what == "buy" and price > 0,
                                                            reservation=float(limit) if what == "buy" else 0.0))
        self.node.record_deals(report)
        return {"purchases": [{k: o.get(k) for k in ("status", "amount", "escrowId")} for o in report["purchases"]],
                "forwards": report["forwards"]}

    async def judge(self, body: dict) -> dict:
        b, eid = self.buyer, str(body.get("escrowId"))
        if not isinstance(body.get("ok"), bool):
            raise ConfigError("body.ok", "expected true (keep it) or false (send it back)")
        order = b.open_orders.get(eid)
        if order is None or order.get("deliveredAt") is None:
            raise NoSuchThing("nothing that arrived is waiting under that id")
        rating, why = _Table(body, "body").num("rating", 5 if body["ok"] else 1, lo=1, hi=5, integer=True), body.get("why")
        if why not in (None, NOT_AS_DESCRIBED, NOT_WANTED):
            raise ConfigError("body.why", f"expected {NOT_AS_DESCRIBED} or {NOT_WANTED}")
        closed = await b.judge(eid, body["ok"], rating, why)
        self.node.record_deals({"purchases": [o for _, o in closed]})
        done = next((o for _, o in closed if o.get("escrowId") == eid), None)
        return {"status": done["status"] if done else "returning" if (b.open_orders.get(eid) or {}).get("returning") else "waiting",
                "escrowId": eid}

    async def complain(self, body: dict) -> dict:
        b, eid = self.buyer, str(body.get("escrowId"))
        deal = next((d for d in self.node.deals if d.get("escrowId") == eid and d.get("status") == "completed"), None)
        if deal is None:
            raise NoSuchThing("no completed purchase by that id")
        settlement = await b.settlement_of(eid, deal["escrow"]) if deal.get("escrow") else None
        if settlement is None:
            raise NoSuchThing("the escrow has no record of it any more, or cannot be reached")
        noted = await b.complain(settlement, str(body.get("reason") or "not-as-promised")[:80])
        deal["complained"] = True
        return {"noted": noted}

    async def person(self, body: dict) -> dict:
        b, did, h = self.buyer, body.get("did"), body.get("request")
        if body.get("end") is True:
            if did not in b.friends:
                raise NoSuchThing("no such friend")
            await b.unfriend(did)
            return {"ended": did}
        if b.social is None:
            raise NoSuchThing("this node does not look for people ([buy.social] is not set up)")
        if body.get("block") is True and isinstance(did, str):
            await b.unfriend(did, block=True)
            return {"blocked": did}
        if not isinstance(body.get("yes"), bool):
            raise ConfigError("body.yes", "expected true or false")
        if isinstance(h, str):
            if h not in b.social.incoming:
                raise NoSuchThing("no such request")
            return {"friends": await b.social.answer_request(h, body["yes"])}
        if did not in b.social.suggestions:
            raise NoSuchThing("no such suggestion")
        return {"asked": await b.social.answer_suggestion(did, body["yes"], str(body.get("note") or "")[:280])}

    async def invite(self, body: dict) -> dict:
        return {"invite": self.buyer.invite()}

    async def join(self, body: dict) -> dict:
        token = body.get("invite")
        if not isinstance(token, str) or not token.strip():
            raise ConfigError("body.invite", "expected the text of an invite")
        try:
            return {"friends": await self.buyer.accept_invite("".join(token.split()))}
        except Exception:  # noqa: BLE001  (cut short when it was copied, or something else altogether: for whoever pasted it that is the same as one that has run out)
            return {"friends": False}

    async def taste(self, body: dict) -> dict:
        p, cat = self.buyer.profile, body.get("category")
        if not isinstance(cat, str) or not 0 < len(cat) <= 60:
            raise ConfigError("body.category", "expected the name of a category")
        like = None if body.get("like") is None else _Table(body, "body").num("like", lo=0.0, hi=1.0)
        if not isinstance(body.get("avoid", False), bool):
            raise ConfigError("body.avoid", "expected true or false")
        p.say(cat, like=like, avoid=body.get("avoid", False), forget=like is None and not body.get("avoid"))
        if body.get("avoid"):
            self.buyer.no_longer(cat)
        await self.buyer.share_card()            # others learn of it from the next card
        return {"likes": {c: round(w, 2) for c, w in p.likes.items()}, "dislikes": sorted(p.dislikes)}

    async def unblock(self, body: dict) -> dict:
        self.buyer.blocked.discard(str(body.get("did")))
        return {"blocked": sorted(self.buyer.blocked)}

    async def ready(self, body: dict) -> dict:
        from .runtime import sell_face  # noqa: PLC0415
        s, eid = sell_face(self.node.agent), str(body.get("escrowId"))
        shelf = s is not None and eid in s.workshop
        if s is None or not await s.made_ready(eid):
            raise NoSuchThing("nothing is being made under that id")
        return {"escrowId": eid, "sent": (s._orders.get(eid) or {}).get("fulfil") is not None, **({"onTheShelf": True} if shelf else {})}

    async def cannot(self, body: dict) -> dict:
        from .runtime import sell_face  # noqa: PLC0415
        s, eid = sell_face(self.node.agent), str(body.get("escrowId"))
        shelf = s is not None and eid in s.workshop
        others = [] if s is None else s.ordered_as_well(eid)
        if s is None or not await s.cannot_make(eid):
            raise NoSuchThing("nothing is being made under that id")
        return {"escrowId": eid, "alsoOrdered": len(others), **({"offTheList": True} if shelf else {"moneyIsBack": eid not in s._orders})}

    async def offer(self, body: dict) -> dict:
        from .runtime import _offer_brief, sell_face  # noqa: PLC0415
        s = sell_face(self.node.agent)
        if s is None:
            raise NoSuchThing("this node has no sell drive")
        cat = body.get("category")
        if cat not in s.capabilities:
            raise ConfigError("body.category", f"not a capability of this node: {cat!r}")
        if "title" in body:
            offer, told = await self._new_thing(s, _Table(body, "body"), s.capabilities[cat]["kind"])
            # (they are told a price; is it one that they said they would pay?)
            asked, their = (s.store.intents.get(str(body.get("for") or "")) or (None, None))[1], s.told_price(offer)
            return {"offer": _offer_brief(s, offer), "told": told, "tooDear": bool(asked) and their > asked["maxPrice"], "_created": True}
        tok = await s.produce(cat, paid=bool(body.get("paid", s.capabilities[cat]["kind"] == INFORMATION)), anyway=True)
        if tok is None:
            raise NoSuchThing(f"nothing was made: inputs are out of stock ({dict(s.stock)}), or it is on offer already")
        if tok == BEGUN:                         # (it is on the list of what is to be made for the shelf)
            return {"offer": None, "beingMade": s.coming_units(cat), "_created": True}
        return {"offer": _offer_brief(s, jws_decode_unverified(tok)[1]), "_created": True}   # our own signature, just made


    async def _new_thing(self, s: MerchantAgent, t: _Table, kind: str) -> tuple[dict, bool]:
        """Something that is not in the settings: the principal says what it is, what it costs, and how many there are."""
        cat, title, text = t.str("category"), t.str("title"), t.str("description", "")
        for name, x, most in (("title", title, 200), ("description", text, 2000)):
            if len(x) > most:
                raise ConfigError(f"body.{name}", f"at most {most} characters")
        price = t.num("price", lo=0.0 if kind == INFORMATION else 0.01, hi=1_000_000.0)
        common = dict(sku=f"{cat}-{os.urandom(4).hex()}", kind=kind, title=title, description=text or title, category=cat, tags=[cat], list_price=round(price, 2))
        least = t.num("least", price, lo=0.01, hi=price) if price else None          # (nothing said about less: then there is no less)
        if kind == PHYSICAL:
            listing = Listing(cost=least / (1 + s.min_margin), least=least, inventory=t.num("pieces", 1, lo=1, hi=1_000_000, integer=True),
                              ship_regions=list(self.node.cfg.sell.regions), **common)
        else:
            content = t.str("content")
            if len(content) > 60_000:
                raise ConfigError("body.content", "at most 60000 characters")
            listing = Listing(content=content, least=least, teaser=(text or title)[:140] if price else None, **common)
        return await s.put_on_offer(listing, t.str("for", None))


def sellers_view(s: MerchantAgent) -> dict:
    """What a person wants to know about what their agent sells for them; and what is asked for that they do not have."""
    return {"wanted": [{"request": r["intentId"], "text": r["text"], "category": r["category"], "kind": r["kind"], "maxPrice": r["maxPrice"], "currency": r.get("currency", "USD"),
                        "quantity": int(r.get("quantity") or 1), "region": r.get("region"), "until": r["expiresAt"]} for r in s.unanswered()[:20]],
            "sells": {c: cap["kind"] for c, cap in s.capabilities.items()}, "makes": [c for c in s.capabilities if not s.only_by_hand(c)],
            "forTheShelf": [{"id": bid, "title": b["listing"].title, "description": b["listing"].description, "quantity": b["listing"].inventory, "readyAt": b["readyAt"]}
                            for bid, b in sorted(s.workshop.items(), key=lambda x: x[1]["readyAt"])],
            "privatePrices": s.count("private_prices"), "sold": [_sale(s, eid, o) for eid, o in _what_to_do_first(s)]}


def _what_to_do_first(s: MerchantAgent) -> list[tuple[str, dict]]:
    """The orders for the page: every one that is being made, what is due first on top (whoever cannot make it has to say so before that day, and has to see it for that: with four
    orders a day the page showed the newest eight, and what was due tomorrow was on none of them), then what has not been sent, and then the newest."""
    making = sorted(((eid, o) for eid, o in s._orders.items() if s.being_made(o) and not o.get("off")), key=lambda x: x[1]["readyAt"])
    there = {eid for eid, _ in making}
    return making + sorted((x for x in s._orders.items() if x[0] not in there), key=lambda x: (x[1]["fulfil"] is not None, -x[1]["at"]))[:20]


def _sale(s: MerchantAgent, eid: str, o: dict) -> dict:
    """One order, for whoever has to make the thing or send it. (What was made for somebody's request says so: they are waiting for just that.)"""
    co = jws_decode_unverified(o["checkout"])[1]           # (our own quote)
    return {"title": co["lineItems"][0]["title"], "description": getattr(s.listings.get(o["sku"]), "description", ""), "quantity": o["qty"], "amount": co["total"]["amount"], "at": o["at"],
            "status": "notSent" if o["fulfil"] is None else "cameBack" if o.get("back") else "inEscrow" if eid in s.unsettled else "paidOut",
            **({"readyAt": o["readyAt"], "escrowId": eid} if s.being_made(o) and not o.get("off") else {}), **({"off": True} if o.get("off") else {}),
            **({"madeFor": s.asked_words[o["sku"]]} if o["sku"] in s.asked_words else {})}


def buyers_view(b: ConsumerAgent, node) -> dict:
    """What a person wants to know about what their agent did for them."""
    names = {p.did: p.name.split(":", 1)[-1] for p in b.peers.values()}
    needs = {n.need_id: n.text for n in b.profile.needs}
    wanted = {n.need_id: n.quantity for n in b.profile.needs if n.is_open(clock.now())}
    now = clock.now()

    def why(o: dict, w: dict) -> list[str]:
        """Why the agent let it in, for a person: a word the page translates, and what it is about."""
        if w.get("need") in needs:
            return ["dear" if w.get("asks") else "near" if w.get("near") else "need", needs[w["need"]]]
        if w["source"] == "friend":
            return ["friend", names.get(w.get("from"), "")]
        if w["source"] == "intent":
            return ["intent", ""]
        return ["explore", o["category"]] if w.get("explore") else ["like", o["category"]]

    def item(oid: str, w: dict) -> dict:
        o = jws_decode_unverified(w["offer"])[1]
        if (cur := b.store.current(o)) is not None:      # its price has changed while it was waiting
            o = cur[1]
        out = {"offerId": oid, "title": o["title"], "description": o.get("description", ""), "kind": o["kind"],
               "category": o["category"], "price": o["price"]["amount"], "currency": o["price"].get("currency", "USD"),
               "producer": o["producer"], "producerName": names.get(o["producer"], ""), "source": w["source"], "pitch": w["pitch"],
               "from": w.get("from"), "why": why(o, w), "caution": w["visibility"] != "ALLOW", "at": w["at"],
               "quantity": wanted.get(w.get("need"), 1),             # how many the button buys
               **({"asks": w["asks"]} if w.get("asks") else {}),      # (as far as its seller came down: more than they said they would pay)
               **({"forYouAlone": True, "othersPay": (b.store.on_sale(o.get("insteadOf", "")) or (None, {"price": {"amount": None}}))[1]["price"]["amount"]} if o.get("for") else {}),
               "expired": o["expiresAt"] < now, "trust": b.trust_view(o["producer"])}
        if o["kind"] == INFORMATION and not o["price"]["amount"]:
            out["content"] = o.get("content")
        elif o.get("teaser") not in (None, o.get("description"), o["title"]):
            out["teaser"] = o["teaser"]
        return out

    def arrived(eid: str, o: dict) -> dict:
        p = jws_decode_unverified(o["offer"])[1]
        return {"escrowId": eid, "title": p["title"], "category": p["category"], "quantity": o["quantity"], "amount": o["amount"],
                "producer": o["producer"], "producerName": names.get(o["producer"], ""), "deliveredAt": o.get("deliveredAt"),
                "takenAsGoodAt": o.get("decideBy"), "returnBy": o.get("returnBy"), "need": (o.get("ctx") or {}).get("need"),
                # it was here before this node noticed: the seller may take the money before the principal has decided
                "sellerCanClaimAt": due if (due := o.get("claimableAt")) and o.get("decideBy") and due < o["decideBy"] else None}

    on_sale: dict[str, str] = {}             # what one can ask for by name around here
    for card in b.store.capabilities(now):
        on_sale.update({c: x["kind"] for c, x in card["categories"].items() if not x.get("trade") or b.profile.trade})
    turned = []
    for d in reversed(b.decision_log):
        if d.get("action") == "reject" and d.get("title"):
            turned.append({"title": d["title"], "reasons": (d.get("args") or {}).get("reasons", []), "t": d.get("t")})
            if len(turned) == 60:
                break
    s = b.social
    people = None
    if s is not None:
        def card(c: dict) -> dict:
            return {k: c.get(k) for k in ("about", "languages", "region", "seeking")} | {"topics": sorted(c["topics"])}
        people = {
            "suggestions": [{"did": d, "match": x["match"], "shared": x["shared"], **card(x["card"])} for d, x in s.suggestions.items()],
            "requests": [{"request": h, "did": x["from"], "note": x["note"], "match": x["match"], "shared": x["shared"],
                          **card(x["card"])} for h, x in s.incoming.items()],
            "waiting": len(s.outgoing), "contacts": [{"did": d, "details": {k: v for k, v in c.items() if isinstance(v, str)}}
                                                     for d, c in s.contacts.items()],
            "myCard": card(jws_decode_unverified(s.my_card())[1])}
    return {
        "inbox": [item(oid, w) for oid, w in reversed(b.unseen.items())][:100], "turnedAway": turned,
        "arrived": [arrived(e, o) for e, o in b.open_orders.items() if o.get("deliveredAt") and not o.get("verdict")],
        "goingBack": [arrived(e, o) for e, o in b.open_orders.items() if o.get("returning")],
        "beingMade": [{**arrived(e, o), "dueAt": o["dueAt"]} for e, o in b.open_orders.items() if b._not_due(o, now)],
        "away": sorted(names.get(d, d[:20]) for d in b.silent),
        "openOrders": len(b.open_orders), "friends": [{"did": d, "name": names.get(d, "")} for d in b.friends], "people": people,
        "likes": {c: round(w, 2) for c, w in sorted(b.profile.likes.items(), key=lambda kv: -kv[1])[:30]},
        "dislikes": sorted(b.profile.dislikes), "onSale": dict(sorted(on_sale.items())[:200]), "blocked": [{"did": d, "name": names.get(d, "")} for d in sorted(b.blocked)][:100],
        "library": node.library(20), "attentionPerDay": b.profile.attention_per_day,
        "mandates": {"budget": b.budget, "maxItemPrice": b.max_item_price, "maxOrderAmount": b.max_order_amount,
                     "maxQuantity": b.most_at_once(PHYSICAL, ""), "left": round(left, 2) if math.isfinite(left := b.left_in_all()) else b.budget,
                     # (when there is less than one thing may cost: from when on there is that much again)
                     "moreAt": b.more_at(min(b.max_item_price, b.budget / max(1, len(b.open_payments)))) if left < min(b.max_item_price, b.budget) else None}}


__all__ = ["Page", "buyers_view"]
