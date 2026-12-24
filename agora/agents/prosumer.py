"""One agent, both drives.

The first principle of the network: an agent actively sells what it has and
actively gets what it needs. v0.2 split the two across classes, so a
manufacturer could not buy its inputs and a reviewer could not buy the goods
it writes about. A ProsumerAgent is one identity (one did:key, one A2A
endpoint, one object store, one Agent Card) with

    seller : the sell drive  (MerchantAgent logic)  read demand -> make -> approach -> reprice
    buyer  : the buy drive   (ConsumerAgent logic)  find -> gather evidence -> compare prices -> pay via escrow

Either drive can be absent; with only one, the agent behaves like the v0.2
class of that kind. The drives share what belongs to the identity (the object
store, the peer table, the replay guard) and keep what belongs to the activity
(brain, skills, memory, counters: two ledgers, one per drive).

The drives feed each other:
  * production that lacks an input becomes a need on the buy drive, and stock
    under the reorder point becomes one before production stalls (derived
    demand: this is what makes a supply chain out of independent agents);
  * a completed purchase of an input adds to the sell drive's stock and sets
    what that input costs; a completed purchase of a sample can become a test
    report the sell drive publishes (``purchase_hook``).

Money: sales are paid into the account of the principal the agent works for
(``payTo`` in the seller-signed checkout), and purchases are paid from that
same account under the principal's AP2 mandates. The agent's key can spend
only what the mandates allow and cannot move the proceeds anywhere.
"""

from __future__ import annotations

import random

import asyncio
from typing import Awaitable, Callable

from .. import clock
from ..a2a.card import skill
from ..mind.profile import Need
from ..protocol.records import verify_instruction
from ..protocol.schema import INFORMATION, PHYSICAL, ProtocolError
from .base import AgoraAgent, Metrics, reply
from .consumer import BUY_CARD_SKILLS, ConsumerAgent
from .merchant import SELL_CARD_SKILLS, MerchantAgent

PurchaseHook = Callable[["ProsumerAgent", object, dict, Need], Awaitable[None] | None]
INPUTS_MAY_RISE = 1.05        # a maker pays so much more for an input than what it has cost lately, also if its goods sell at their lowest price: that rises with it
INPUTS_MAY_COST = 2.0         # ... but not one step after another without end: up to so many times what its settings say that the input usually costs


class ProsumerAgent(AgoraAgent):
    role = "prosumer"
    description = "Sells what it has and buys what it needs, directly with other agents, under one identity"

    def __init__(self, name: str, *, sell: dict | None = None, buy: dict | None = None,
                 inputs: dict[str, dict] | None = None, purchase_hook: PurchaseHook | None = None, **kw):
        """sell / buy: keyword arguments of MerchantAgent / ConsumerAgent (without name and transport).

        inputs: how the buy drive restocks what production consumes, per input category:
            {"kind": "physical" | "information", "lot": units per order, "reorder_point": units,
             "text": what to ask for, "max_price"?: per-unit ceiling}
        purchase_hook(agent, candidate, outcome, need): called after every purchase the buy drive made for a need."""
        if sell is None and buy is None:
            raise ValueError("an agent needs at least one drive")
        self._has_sell, self._has_buy = sell is not None, buy is not None
        super().__init__(name, **kw)
        self.inputs_cfg: dict[str, dict] = dict(inputs or {})
        self.purchase_hook = purchase_hook
        self.seller: MerchantAgent | None = None
        self.buyer: ConsumerAgent | None = None
        if buy is not None:
            self.buyer = ConsumerAgent(name, **buy, **kw)
        if sell is not None:
            sell = dict(sell)
            if self.buyer is not None:   # proceeds go to the account purchases are paid from
                sell.setdefault("payout", self.buyer.principal_did)
            self.seller = MerchantAgent(name, **sell, **kw)
            if self.buyer is not None:   # two drives, two streams of chance: not the same draws twice
                self.seller.rng = random.Random(f"{kw.get('rng_seed', 0)}/sell")
        if self.seller is not None and self.buyer is not None:   # both sides: as much of each as either needs
            self.store.per_topic = {k: max(self.seller.store.per_topic[k], self.buyer.store.per_topic[k])
                                    for k in self.store.per_topic}
        elif self.seller is not None:
            self.store.per_topic = self.seller.store.per_topic
        for face in self.faces():
            self._adopt(face)
        if self.seller is not None:
            self.seller.on_shortage = self._on_shortage
            self.seller.most_input = self._most_input
        if self.buyer is not None:
            self.buyer.on_purchase = self._on_purchase
            if self.seller is not None:
                self.buyer.on_input = self.seller.input_arrived
        if self.seller is not None and self.buyer is not None:
            self.handlers["agora.query"] = self.on_query
            self.handlers["agora.interest.share"] = self.on_interest_share

    # ------------------------------------------------------------ one identity, two faces
    def faces(self) -> list[AgoraAgent]:
        return [f for f in (self.seller, self.buyer) if f is not None]

    def _adopt(self, face: AgoraAgent) -> None:
        if face.did != self.did or face.rpc_url != self.rpc_url:
            raise ValueError("a drive must share the agent's identity and endpoint")
        face.store = self.store                  # one verified view of the network
        face.peers = self.peers                  # one peer table
        face.known_topics = self.known_topics
        face.client = self.client
        face.fresh_nonce = self.fresh_nonce      # one replay guard: a signed request is accepted once per identity
        face.silent = self.silent                # who did not answer the one is not there for the other
        face.note = lambda op, data: self.note(op, data)   # one log (looked up when used: a node replaces it later)
        face.server = self.server                # one endpoint: the tasks a drive opens and closes are the agent's
        face.task_owner = self.task_owner        # one table of who opened which task (the endpoint checks steps against it)
        face._checked_steps = self._checked_steps
        face.ingest = self.ingest                # one intake: each new object reaches both drives' hooks once
        face._reacting = self._reacting
        for msg_type, handler in face.handlers.items():
            if msg_type not in ("agora.gossip", "agora.gossip.push", "agora.hello", "agora.find"):   # (about what both drives carry)
                self.handlers[msg_type] = handler

    def roles(self) -> list[str]:
        return (["producer"] if self._has_sell else []) + (["consumer"] if self._has_buy else [])

    def card_skills(self) -> list[dict]:
        return (super().card_skills() + (SELL_CARD_SKILLS if self._has_sell else [])
                + (BUY_CARD_SKILLS if self._has_buy else [])
                + [skill("agora.both-drives", "Sells and buys", "One identity that actively sells what it has "
                         "and actively sources what it needs", ["prosumer"])])

    def ledgers(self) -> list[Metrics]:
        return [self.metrics] + [f.metrics for f in self.faces()]

    # ------------------------------------------------------------ what this agent carries: what its drives do
    def own_topics(self) -> set[str] | None:
        out: set[str] = set()
        for face in self.faces():
            topics = face.topics()
            if topics is None:
                return None
            out |= topics
        return out

    def own_kinds(self) -> frozenset:
        return frozenset().union(*(f.own_kinds() for f in self.faces()))

    def knows(self, did: str) -> bool:
        return any(f.knows(did) for f in self.faces())

    @property
    def decision_log(self) -> list[dict]:
        out = []
        for f in self.faces():
            out += [{**e, "drive": "sell" if f is self.seller else "buy"} for e in f.decision_log]
        return out

    def housekeeping(self) -> None:
        for f in self.faces():
            f.housekeeping()

    def reacts_to(self, kind: str, payload: dict) -> bool:
        return any(face.reacts_to(kind, payload) for face in (self.seller, self.buyer) if face is not None)

    async def on_new_object(self, kind: str, payload: dict) -> None:
        for face in self.faces():
            await face.on_new_object(kind, payload)

    # ------------------------------------------------------------ messages both drives answer
    async def on_query(self, ctx, data, handle):
        """"Do you have / know something for this need?" is verified once, then answered by the sell drive
        (what we have or can make) and, for confirmed friends only, by the buy drive (what our principal liked)."""
        q = verify_instruction(data["query"], "agora.query")
        if q.get("target") != self.did or not self.fresh_nonce(q["nonce"]):
            self.metrics.inc("forged_or_replayed")
            raise ProtocolError("query addressed to another agent, or replayed")
        items = await self.seller.answer_query(q) + self.buyer.answer_friend_query(q)
        return reply({"type": "agora.query.reply", "items": items[:6]})

    async def on_interest_share(self, ctx, data, handle):
        await self.seller.on_interest_share(ctx, data, handle)   # a subscriber's card: whom to approach
        return await self.buyer.on_interest_share(ctx, data, handle)   # a friend's card: whom to forward to

    # ------------------------------------------------------------ the drives feed each other
    def _input_price_limit(self, input_cat: str) -> float:
        """The most a unit of this input may cost for the goods made from it to keep their minimum margin. (Others hear it, and what the goods are to
        fetch, and could subtract the one from the other: so it is worked out from the cost that others may know, see MerchantAgent.nobody_knows.)"""
        cfg, s = self.inputs_cfg.get(input_cat, {}), self.seller
        limits = []
        for cat, cap in s.capabilities.items():
            per = (cap.get("inputs") or {}).get(input_cat)
            if per:
                other = sum(p * s.input_cost.get(ic, (cap.get("input_price") or {}).get(ic, 0.0))
                            for ic, p in cap["inputs"].items() if ic != input_cat)
                limits.append((s.price_for(cat) / (1 + s.min_margin) - cap["unit_cost"] - s.nobody_knows(cat) - other) / per)
        limit = min(limits) if limits else float(cfg.get("max_price", 0.0))
        # (at its lowest price, what is left for the input is what that cost last time, to the cent. If that were all, it could never pay a cent more, and would stop
        # making anything; but its own price follows what its inputs cost)
        usual = max(((cap.get("input_price") or {}).get(input_cat, 0.0) for cap in s.capabilities.values() if input_cat in (cap.get("inputs") or {})), default=0.0)
        may_rise = INPUTS_MAY_RISE * s.input_cost.get(input_cat, usual)
        limit = max(limit, min(may_rise, INPUTS_MAY_COST * usual) if usual else may_rise)
        if cfg.get("max_price"):
            limit = min(limit, float(cfg["max_price"]))
        return round(max(0.01, limit), 2)

    def request_input(self, input_cat: str, units: int = 0) -> Need | None:
        """Turn an input the sell drive lacks (or is about to lack) into a need on the buy drive.

        One open need per input: a shortage reported twice, or a shortage on top of a routine reorder,
        does not order twice.

        Never more at a time than our principal has signed for: no seller takes such an order, and as long as it was looked for nothing else was ordered. (Somebody asked for
        forty jackets, which costs nothing. The agent looked for forty pieces of wool, twice of what it may order; its only supplier said no, had that held against it, and the
        house was without wool for twelve days out of twenty: the eighteenth verification.) And if more than the usual lot is not to be had by tonight, the usual lot will do."""
        if self.buyer is None or input_cat not in self.inputs_cfg:
            return None
        cfg, now = self.inputs_cfg[input_cat], clock.now()
        kind, lot = cfg.get("kind", PHYSICAL), int(cfg.get("lot", 1))
        for n in self.buyer.profile.needs:   # open, or waiting for an order that is paid and not settled yet
            if n.purpose == "input" and n.category == input_cat and (n.status == "pending" or n.is_open()):
                if n.status != "pending" and n.quantity > max(1, lot) and now - n.created_at > 6 * 3600.0:
                    n.quantity, n.intent_token = max(1, lot), None
                    self.buyer.fresh_start(n.need_id)
                if n.status == "pending" or n.text == cfg.get("text", input_cat):
                    return n
                n.status = "expired"         # the settings say something else now. What was found and read for the old words is no answer to the new ones
        qty = 1 if kind == INFORMATION else max(1, min(max(lot, int(units)), self.buyer.most_at_once(kind, input_cat)))
        need = self.buyer.profile.add_need(
            text=cfg.get("text", input_cat), kind=kind, category=input_cat, max_price=self._input_price_limit(input_cat),
            quantity=qty, purpose="input", ttl_s=cfg.get("ttl_s", 48 * 3600))
        self.metrics.inc("input_needs")
        return need

    def _most_input(self, input_cat: str) -> float:
        return 0 if self.buyer is None or input_cat not in self.inputs_cfg else self.buyer.most_at_once(self.inputs_cfg[input_cat].get("kind", PHYSICAL), input_cat)

    def _on_shortage(self, input_cat: str, units: int) -> None:
        self.metrics.inc("shortages")
        self.request_input(input_cat, units)

    def replenish(self) -> int:
        """Anticipate: reorder each input whose stock is under its reorder point."""
        if self.seller is None:
            return 0
        n = 0
        for input_cat, cfg in self.inputs_cfg.items():
            if self.seller.stock[input_cat] < cfg.get("reorder_point", 0):
                n += self.request_input(input_cat) is not None
        return n

    async def _on_purchase(self, candidate, outcome: dict, need: Need) -> None:
        if need.purpose == "input" and outcome["status"] == "completed":      # (it is in stock already: see input_arrived)
            self.metrics.inc("inputs_bought", 1 if need.kind == INFORMATION else int(outcome.get("quantity", 1)))
        if self.purchase_hook is not None:
            res = self.purchase_hook(self, candidate, outcome, need)
            if asyncio.iscoroutine(res):
                await res

    # ------------------------------------------------------------ one tick
    async def sell_step(self) -> dict:
        """Read demand, make, approach; then turn what production will need into needs."""
        report = await self.seller.step() if self.seller is not None else {"produced": 0, "proposed": 0, "blocked": 0}
        if self.buyer is not None:
            report["reordered"] = self.replenish()
        return report

    async def buy_step(self) -> dict | None:
        """Find, weigh the evidence, compare prices, pay."""
        return await self.buyer.step() if self.buyer is not None else None

    async def step(self) -> dict:
        sold = await self.sell_step()
        bought = await self.buy_step()
        return {"sell": sold, "buy": bought}


__all__ = ["ProsumerAgent"]
