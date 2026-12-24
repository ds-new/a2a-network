"""Basic market skills every agent has (no X components involved).

Buy drive:   match_needs, trust, labels_check, search_local, ask_peers, query_producers,
             evidence, ask_reviewers
Sell drive:  demand_scan
"""

from __future__ import annotations

import asyncio
from collections import Counter, defaultdict

from .. import clock
from ..mind.reading import FITS, NO, OPEN
from ..mind.skills import Skill
from ..protocol.records import sign_instruction, verify_settlement
from ..protocol.schema import INFORMATION, PHYSICAL, card_price_cap, endorsement_chain, there_by, to_be_had, verify_offer
from ..protocol.store import topic
from ..ranking.pipeline import Candidate
from ..ranking.retrieval import text_vector
from .wording import asks_more, same_name, share_of_words

# ------------------------------------------------------------------ consumer

def words_found(need, offer: dict) -> float:
    return share_of_words(need.text, need.category, offer, need.max_price, need.quantity)


def says_more(need) -> bool:
    """Does it say more than which category it is about?"""
    return asks_more(need.text, need.category)


def to_read(need) -> bool:
    """Is it something for a model, if the agent has one that reads? (A sample to be tested was picked out already, and goes by its name.)"""
    return need.purpose != "sample" and says_more(need)


def is_it(need, offer: dict) -> bool:
    """By its words alone, is an offer of the right category so surely what was asked for that it can be bought? If it is called just that, or if
    nothing but the category was named: see agora/skills/wording.py."""
    return not says_more(need) or same_name(need.text, offer["title"])


def could_be(agent, item: Candidate, need) -> bool:
    """All but the words: is it the kind of thing, from somebody who comes into question, to be had by the piece and here, at a price
    that can come down to the limit? And not something the agent is done with."""
    o, price = item.offer, item.offer["price"]["amount"]
    return (o["kind"] == need.kind and o["category"] == need.category and o["producer"] != agent.did and o["producer"] not in agent.blocked and to_be_had(o, need.quantity)
            and (not need.only_producer or o["producer"] == need.only_producer) and o.get("minQuantity", 1) <= need.quantity
            and price <= need.max_price * (1.15 if agent.haggle else 1.0) and not agent.done_with(o, need) and agent.memory.may_ask(o["offerId"])
            and (o["kind"] != PHYSICAL or (agent.profile.region in o["shipping"]["regions"] and there_by(o["shipping"], need.by)
                                            and int(o["shipping"].get("leadDays", 0)) <= agent.profile.max_lead_days))
            and (price > 0 or o["offerId"] not in agent.memory.decided))


NEED_FIT_MIN = 0.55    # an offer with at least this fit is what a need asks for


def need_fit(agent, item: Candidate, need) -> float:
    """How far an offer is what a need asks for: by what a model made of the words, if the agent has one that reads (agora/mind/reading.py),
    else by the category and the words they have in common."""
    o = item.offer
    if o["kind"] != need.kind or o["category"] != need.category:
        return 0.0
    if o["producer"] == agent.did or (need.only_producer and o["producer"] != need.only_producer):
        return 0.0
    if o.get("minQuantity", 1) > need.quantity:   # a wholesale lot does not meet a need for one
        return 0.0
    if o["kind"] == PHYSICAL and not (there_by(o["shipping"], need.by) and to_be_had(o, need.quantity)):       # nor does what comes when it is too late, or is gone
        return 0.0
    said = agent.memory.reading(need.need_id, o)
    if said == NO or (said is None and agent.text_reader is not None and agent.text_reader.counts and to_read(need)):
        return 0.0                      # read, and it is something else; or it has not been read yet
    if said == OPEN:
        fit = 0.5
    elif said is None and agent.profile.exact_words and not is_it(need, o):
        fit = 0.26 + 0.24 * words_found(need, o)        # the right kind of thing, and nobody knows more than that: shown, what has more of the words first
    else:
        fit = 1.0 if said == FITS else 0.6 + 0.4 * min(1.0, 2 * float(agent.text_vec(item.offer_id, o) @ text_vector(need.text)))
    price = o["price"]["amount"]
    if price > need.max_price and not agent.haggle:     # the price on the label is the price
        return 0.0
    if price > need.max_price * 1.15:   # out of reach even after negotiating
        fit *= 0.4
    elif price > need.max_price:        # may come down in negotiation
        fit *= 0.85
    return round(fit, 3)


async def match_needs(agent, items: list[Candidate]) -> dict[str, tuple]:
    needs = agent.profile.open_needs()
    out = {}
    for it in items:
        out[it.offer_id] = max(((n, need_fit(agent, it, n)) for n in needs), key=lambda x: x[1], default=(None, 0.0))
    return out


def track_record(st: dict) -> float:
    """What a seller's verifiable history says, in 0..1.

    Good news and bad news do not weigh the same, because they do not cost the same to fake. Purchases by
    strangers are cheap to stage: a seller can be its own customer for the price of the escrow's fee. So they
    raise this from 0.5 to 0.75 at most, which four of them do. Refunds and complaints take a real purchase
    each, paid to the seller, and the seller cannot hide them. So their share of all orders (with a weak prior
    of one in twenty) pulls this down without a floor: at two in five nothing is left. (What a buyer sent back and
    calls as described is no news about the seller, and counts on neither side.)"""
    back = st["refunds"] - st.get("unwanted", 0)
    n, bad = st["sales"] + back, back + st["complaints"]
    share = (bad + 0.1) / (n + 2)
    return (0.5 + 0.0625 * min(4, st["buyers"])) * max(0.0, 1.0 - 2.5 * share)


async def trust(agent, items: list[Candidate]) -> dict[str, float]:
    """First-hand experience + verified settlement stats (+ UserCred if the agent has the X skill) + labels."""
    dids = sorted({it.producer for it in items})
    await agent.refresh_records(dids)
    rep = await agent.skills.call(agent, "x_reputation", dids=dids) if agent.skills.has("x_reputation") else {}
    now, waits_for = clock.now(), agent.owes_us()
    out = {}
    for d in dids:
        t = 0.5 * agent.memory.trust(d) * (0.65 if d in waits_for else 1.0) + 0.5 * track_record(agent.store.merchant_stats(d))
        if d in rep:
            t = 0.6 * t + 0.4 * (0.3 + 0.7 * rep[d])
        for lab in agent.store.labels_for(d, agent.labelers, now):
            if lab["label"] in ("fraud", "scam-risk", "hash-mismatch"):
                t *= 1 - 0.8 * lab["severity"]
        out[d] = round(t, 3)
    return out


async def labels_check(agent, items: list[Candidate]) -> dict[str, tuple[str, str | None]]:
    now = clock.now()
    out = {}
    for it in items:
        labs = agent.store.labels_for(it.producer, agent.labelers, now) + agent.store.labels_for(it.offer_id, agent.labelers, now)
        sev = max((lab["severity"] for lab in labs if lab["label"] in ("fraud", "hash-mismatch", "scam-risk")), default=0.0)
        out[it.offer_id] = ("DROP", "label") if sev >= 0.5 else ("INTERSTITIAL", "label") if sev >= 0.3 else ("ALLOW", None)
    return out


LIKED = 0.3          # how much a category has to be to the principal's taste for the agent to look around in it


def within_reach(agent, offer: dict, need=None, explore: bool = False) -> bool:
    """Could the principal have this at all: does it ship to them, is it not sold by the lot only, and for a request, can
    its price come down to the limit? If nothing was asked for: is it news to them, to their taste (or, to explore,
    something they have not said anything about), within what they said they would look at, and not one more thing from a
    seller they have seen enough of today? Asked before the best few are taken: what is not to be shown takes up no place."""
    p, price = agent.profile, offer["price"]["amount"]
    if (offer.get("minQuantity", 1) > (need.quantity if need is not None else p.max_quantity)
            or offer["kind"] == PHYSICAL and (p.region not in offer["shipping"]["regions"] or not to_be_had(offer, need.quantity if need is not None else 1))):
        return False
    if need is not None:        # (what its seller has just said it does not have is not found: the seller is asked, then)
        return price <= need.max_price * (1.15 if agent.haggle else 1.0) and agent.memory.may_ask(offer["offerId"])
    return (offer["category"] not in p.dislikes and (explore or p.like(offer["category"]) >= LIKED)
            and price <= p.price_ceiling(offer["kind"], offer["category"]) and (p.trade or not offer.get("trade"))
            and offer["offerId"] not in agent.memory.passed and agent.memory.may_ask(offer["offerId"]) and agent.memory.is_news(offer)
            and agent.finds_left(offer["producer"]) > 0)


VARIETY = 0.85        # what one more of the same category counts for, next to the one before


async def search_local(agent, need=None, k: int = 10, explore: bool = False) -> list[Candidate]:
    """Search verified offers already known: for a need, for the principal's interests (newest first, and the more
    there is of one category, the less one more of it counts), or (explore=True) in categories the principal never
    mentioned and the agent has barely tried."""
    now = clock.now()
    want = text_vector(need.text) if need is not None else None
    scored = []
    for oid, (tok, p) in agent.store.offers.items():
        if agent.done_with(p, need) or p["producer"] in agent.blocked or p["expiresAt"] < now:
            continue
        if p["producer"] == agent.did or not within_reach(agent, p, need, explore):
            continue
        cat = p["category"]
        if need is not None:
            if cat != need.category or p["kind"] != need.kind:
                continue
            if need.only_producer and p["producer"] != need.only_producer or agent.memory.reading(need.need_id, p) == NO:
                continue
            s = float(agent.text_vec(oid, p) @ want)
        elif explore:
            if cat in agent.profile.stated_likes or agent.memory.categories[cat]["shown"] >= 2:
                continue
            s = -agent.memory.categories[cat]["shown"] + 0.1 * agent.rng.random()
        else:
            s = agent.profile.like(cat)
        scored.append((s + 1e-9 * (p["createdAt"] - now), oid, tok, p))        # (the newer of two that are liked the same)
    scored.sort(reverse=True)
    if need is None and not explore:
        n: Counter = Counter()
        for i, (s, oid, tok, p) in enumerate(scored):
            scored[i] = (s * VARIETY ** n[p["category"]], oid, tok, p)
            n[p["category"]] += 1
        scored.sort(reverse=True)
    return [Candidate(oid, tok, p, "search") for _, oid, tok, p in scored[:k]]


def _sellers_known(agent, need) -> int:
    """How many agents that supply this kind of thing are known here (by an offer or a capability card)?"""
    now = clock.now()
    known = {p["producer"] for _, p in agent.store.offers.values()
             if p["category"] == need.category and p["kind"] == need.kind and p["expiresAt"] >= now and not p.get("about")}
    known |= {c["agent"] for c in agent.store.capabilities(now)
              if (e := c["categories"].get(need.category)) and e["kind"] == need.kind and not e.get("advises")}
    return len(known - {agent.did} - set(agent.blocked))


def _here_already(agent, need) -> bool:
    """Is there something in the agent's own store that would do?"""
    here = (Candidate(oid, tok, p, "search") for oid, (tok, p) in agent.store.offers.items() if p["category"] == need.category and p["expiresAt"] >= clock.now())
    return any(could_be(agent, it, need) and need_fit(agent, it, need) >= NEED_FIT_MIN for it in here)


async def find_sellers(agent, need, enough: int = 3) -> int:
    """Ask a few agents that carry this topic what is on offer, if hardly any seller of it is known here; or if there is so much on it that
    this agent carries only a share, and nothing of that would do. What they hold on it that comes closest to the need (offers and capability
    cards, each signed by its author) goes into the store, for the other skills to use. Returns how many objects were new."""
    topics = {topic(need.category, True)} if need.purpose == "input" else {topic(need.category), topic(need.category, True)}
    if agent.asked_around.get(need.category) == clock.now():
        return 0
    if _sellers_known(agent, need) >= enough and (not any((t, "sellers") in agent.store.shares for t in topics) or _here_already(agent, need)):
        return 0
    if not agent.its_turn("find", need.need_id):
        return 0
    agent.asked_around[need.category] = clock.now()   # once per tick and category, whatever comes of it
    if len(agent.asked_around) > 200:
        del agent.asked_around[next(iter(agent.asked_around))]
    return await agent.find(topics, like=need.text)


async def _all_answers(agent, calls: dict[str, tuple[str, dict]]) -> list[tuple[str, dict]]:
    """Ask several agents at the same time: {who: (where, what)} -> [(who, answer)], in the order given, without those who gave none. It
    takes as long as the slowest needs: agents that think before they answer are no reason for a round to last ten times as long."""
    async def one(did: str, url: str, what: dict):
        try:
            return did, await agent.send(url, what)
        except Exception:  # noqa: BLE001
            agent.metrics.inc("query_fail")
            return did, None
    return [(did, res) for did, res in await asyncio.gather(*(one(d, *c) for d, c in calls.items())) if res is not None]


def _entries(agent, res) -> list[dict]:
    """What is in the answer to a question. Whoever answers may be anyone: what is no list, and what is no entry, is left out."""
    got = (agent.status_data(res, "agora.query.reply") or {}).get("items")
    return [e for e in got[:20] if isinstance(e, dict)] if isinstance(got, list) else []


def _items_from_reply(entries: list[dict], source: str, sender: str, in_network: bool) -> list[Candidate]:
    out = []
    for e in entries[:6]:
        try:
            if e.get("endorsement"):
                ch = endorsement_chain(e["endorsement"])
                out.append(Candidate(ch["offer"]["offerId"], ch["offerToken"], ch["offer"], source, in_network=in_network,
                                     endorsers=ch["endorsers"], endorsement_token=e["endorsement"], meta={"from": sender}))
            else:
                offer = verify_offer(e["offer"])
                out.append(Candidate(offer["offerId"], e["offer"], offer, source, in_network=in_network,
                                     meta={"from": sender, "pitch": e.get("pitch", "")}))
        except Exception:  # noqa: BLE001  unverifiable entries are ignored
            continue
    return out


async def _keep(agent, need, told: list[tuple[str, str]]) -> None:
    """What we were told in answer to a question, (by whom, the signed object): verified, and kept for a while."""
    for who in dict.fromkeys(w for w, _ in told):
        await agent.ingest([token for w, token in told if w == who], asked=f"{need.category} {who}")


def signed_query(agent, target: str, need, **extra) -> dict:
    """An agora.query whose asker is proven by signature and bound to one recipient (friends answer only friends)."""
    return {"type": "agora.query", "query": sign_instruction(agent.key, {"type": "agora.query", "target": target,
                                                                          "need": need.brief(), **extra})}


async def ask_peers(agent, need, limit: int = 3) -> list[Candidate]:
    """Ask friends' agents whether they know something that satisfies this need."""
    friends = [f for f in sorted(agent.friends.items(), key=lambda kv: (0 if agent.as_before else agent.times_asked("friend", need.need_id, kv[0]), -agent.memory.friend_precision(kv[0])))[:limit]
               if agent.its_turn("friend", need.need_id, f[0])]
    out: list[Candidate] = []
    for did, res in await _all_answers(agent, {did: (url, signed_query(agent, did, need)) for did, url in friends}):
        out += _items_from_reply(_entries(agent, res), "friend", did, True)
    await _keep(agent, need, [(c.meta["from"], c.endorsement_token or c.token) for c in out])
    return out


async def query_producers(agent, need, limit: int = 4) -> list[Candidate]:
    """Ask agents that make this kind of thing: those whose offers we have seen, and those whose
    capability card says they can supply it (their shelf may be empty today; they can make to order). A few at a time, and the next time those that have not
    been asked yet (before v0.8 it was the same four every time, and the fifth, who had it, was never asked)."""
    latest: dict[str, tuple[float, str]] = {}
    for _, p in agent.store.offers.values():
        if p["category"] == need.category and p["kind"] == need.kind and p["producer"] not in agent.blocked \
                and p["producer"] != agent.did and not p.get("about"):
            if p["createdAt"] > latest.get(p["producer"], (0, ""))[0]:
                latest[p["producer"]] = (p["createdAt"], p["producerUrl"])
    for card in agent.store.capabilities(clock.now()):
        c = card["categories"].get(need.category)
        if (c and c["kind"] == need.kind and not c.get("advises") and c["minQuantity"] <= need.quantity
                and card["agent"] not in agent.blocked and card["agent"] != agent.did
                and (need.kind != PHYSICAL or not card["regions"] or agent.profile.region in card["regions"])):
            latest.setdefault(card["agent"], (0.0, card["agentUrl"]))
    if need.only_producer:
        latest = {d: v for d, v in latest.items() if d == need.only_producer}

    def rank(kv):
        # producers somebody has verifiably bought from come first: a capability card alone is a claim, and
        # claims are free, so card-only newcomers must not crowd proven producers out of the few we ask
        proven = agent.store.merchant_stats(kv[0])["buyers"] > 0
        return (0 if agent.as_before else agent.times_asked("seller", need.need_id, kv[0]), not proven, -agent.memory.trust(kv[0]))

    targets = [t for t in sorted(latest.items(), key=rank)[:limit] if agent.its_turn("seller", need.need_id, t[0])]
    out: list[Candidate] = []
    for did, res in await _all_answers(agent, {did: (url, signed_query(agent, did, need, region=agent.profile.region)) for did, (_, url) in targets}):
        got = _items_from_reply(_entries(agent, res), "producer-query", did, False)
        for c in got:
            if c.producer == did:       # it says itself that it has it (again)
                agent.memory.no_deal.pop(c.offer_id, None)
        out += got
    await _keep(agent, need, [(c.meta["from"], c.token) for c in out])
    return out


# ------------------------------------------------------------------ evidence: information before a purchase

UNTESTED_Q = 0.5   # quality assumed for goods nobody the agent listens to has tested


def _report_proof_ok(agent, author: str, about: dict) -> bool:
    """A test report counts only if its author really bought from the producer it rates: the escrow's signed
    settlement inside the report must name the author as buyer and the rated producer as seller."""
    tok = about.get("settlement")
    if not isinstance(tok, str):
        return False
    try:
        st = verify_settlement(tok)
    except Exception:  # noqa: BLE001  unverifiable proof: the report is ignored
        return False
    # whose word counts that the purchase happened: the escrows this agent itself pays through, plus any
    # it was told to trust. An escrow nobody vouches for could "settle" purchases that never took place.
    trusted = set(getattr(agent, "escrows", ())) | set(agent.store.trusted_escrows)
    return (st["buyer"] == author and st["merchant"] == about["producer"] and st["category"] == about["category"]
            and st["status"] == "released" and st["kind"] == PHYSICAL   # kept and paid for: a smear by buy-and-return is not a test
            and (not about.get("offerId") or about["offerId"] in st["offerIds"])
            and st["escrow"] in trusted)


def evidence_view(agent) -> dict[tuple[str, str], list[tuple[str, float]]]:
    """(producer, category) -> [(reviewer, score)] from the test reports in the agent's own store.

    Reports by the rated producer itself, and reports without a valid proof of purchase, are left out.
    One score per reviewer (its newest). Recomputed only when the store changes; reviewers the agent has
    blocked are dropped on every read, so blocking one takes effect at once."""
    proofs: dict[str, bool] = agent.__dict__.setdefault("_report_proofs", {})

    def compute(a):
        if len(proofs) > 5000:   # of reports that are gone from the store nothing needs to be remembered
            for oid in [o for o in proofs if o not in a.store.offers]:
                del proofs[oid]
        newest: dict[tuple[str, str], dict[str, tuple[float, float]]] = defaultdict(dict)
        for oid, (_, p) in a.store.offers.items():
            about = p.get("about")
            if not about or p["producer"] == about["producer"]:
                continue
            ok = proofs.get(oid)
            if ok is None:
                ok = proofs[oid] = _report_proof_ok(a, p["producer"], about)
            if not ok:
                continue
            cur = newest[(about["producer"], about["category"])].get(p["producer"])
            if cur is None or p["createdAt"] > cur[1]:
                newest[(about["producer"], about["category"])][p["producer"]] = (float(about["score"]), p["createdAt"])
        return {k: [(lab, sc) for lab, (sc, _) in v.items()] for k, v in newest.items()}

    view = agent.cached("evidence_view", compute)
    blocked = getattr(agent, "blocked", None)
    if not blocked:
        return view
    kept = {k: [(lab, sc) for lab, sc in v if lab not in blocked] for k, v in view.items()}
    return {k: v for k, v in kept.items() if v}


async def evidence(agent, items: list[Candidate]) -> dict[str, dict]:
    """What independent tests say about each candidate's producer in its category.

    Returns {offer id: {"q": quality estimate in [0, 1], "n": number of reports}}. Unknown goods are assumed
    untested (UNTESTED_Q, deliberately no better than a mediocre test result, so that staying untested or
    starting over under a new name is never the better move); each report pulls the estimate toward its
    score with the weight the agent gives that reviewer (memory.lab_weight).

    Reviewers the agent has no reason to tell apart count as one voice together: those its principal did
    not choose and whose scores it has never been able to compare with a purchase of its own. Identities
    are free and a staged purchase costs an escrow fee, so ten unknown reviewers must not weigh ten times
    what one does."""
    return tested(agent, items)


def tested(agent, items: list[Candidate]) -> dict[str, dict]:
    """(``evidence``, for whoever cannot wait: it only reads what the agent has.)"""
    view = evidence_view(agent)
    trusted = getattr(agent, "reviewers", set())
    out = {}
    for it in items:
        reports = view.get((it.producer, it.offer["category"]), [])
        num, den, unknown = UNTESTED_Q, 1.0, []
        for lab, score in reports:
            if lab not in trusted and (agent.memory.labs.get(lab) or {}).get("n", 0) <= 0:
                unknown.append(score)
                continue
            w = 2.0 * agent.memory.lab_weight(lab, lab in trusted)
            num, den = num + w * score, den + w
        if unknown:
            w = 2.0 * agent.memory.lab_weight("", False)
            num, den = num + w * sum(unknown) / len(unknown), den + w
        out[it.offer_id] = {"q": round(num / den, 3), "n": len(reports)}
    return out


async def ask_reviewers(agent, need, limit: int = 2) -> list[Candidate]:
    """Before buying goods: ask agents that test this category what they found and what they recommend.

    Their test reports go into the agent's store (the ``evidence`` skill reads them); what comes back as
    candidates are the offers they endorse. Buying through such an endorsement pays the reviewer the
    producer's referral fee, which is how free test reports are paid for."""
    now = clock.now()
    advisers: dict[str, str] = {}
    for card in agent.store.capabilities(now):
        c = card["categories"].get(need.category)
        if c and c.get("advises") and card["agent"] not in agent.blocked and card["agent"] != agent.did:
            advisers[card["agent"]] = card["agentUrl"]
    for _, p in agent.store.offers.values():  # authors of test reports the agent already holds
        if (p.get("about") or {}).get("category") == need.category and p["producer"] not in agent.blocked \
                and p["producer"] != agent.did:
            advisers.setdefault(p["producer"], p["producerUrl"])
    trusted = getattr(agent, "reviewers", set())
    targets = sorted(advisers.items(), key=lambda kv: -agent.memory.lab_weight(kv[0], kv[0] in trusted))[:limit]
    out: list[Candidate] = []
    reports: list[tuple[str, str]] = []
    for did, res in await _all_answers(agent, {did: (url, signed_query(agent, did, need, region=agent.profile.region, want="evidence")) for did, url in targets}):
        entries = _entries(agent, res)
        reports += [(did, e["offer"]) for e in entries[:8] if isinstance(e.get("offer"), str)]
        out += [c for c in _items_from_reply([e for e in entries if e.get("endorsement")], "review", did, False)
                if c.endorsers == [did]]  # the reviewer's own endorsement, not a chain it relays
    await _keep(agent, need, reports + [(c.meta["from"], c.endorsement_token) for c in out])
    agent.metrics.inc("evidence_asked")
    return out


def consumer_base_skills() -> list[Skill]:
    return [
        Skill("match_needs", "For each candidate, the open need it best satisfies and a fit score in [0,1].",
              {"items": "candidate item ids"}, match_needs),
        Skill("trust", "Trust in each candidate's producer: own experience, verified settlements, labels "
              "(plus UserCred when x_reputation is available).", {"items": "candidate item ids"}, trust),
        Skill("labels_check", "Verdict from labels published by the labelers the principal subscribes to.",
              {"items": "candidate item ids"}, labels_check),
        Skill("search_local", "Search verified offers the agent already knows (from gossip) for a need, for the "
              "principal's interests, or with explore=true in categories the principal never mentioned.",
              {"need": "need id or null", "k": "max results", "explore": "bool"}, search_local),
        Skill("find_sellers", "Ask agents that carry this category what is on offer in it that is like what a need asks for, when hardly any "
              "seller of it is known here, or too many to carry them all; stores what they hold.", {"need": "need id"}, find_sellers, asks=True),
        Skill("ask_peers", "Ask friends' agents over A2A what they know that satisfies a need.",
              {"need": "need id"}, ask_peers, asks=True),
        Skill("query_producers", "Ask producers that make this category over A2A for matching offers; finds them "
              "from offers seen and from capability cards (made-to-order producers with nothing on the shelf).",
              {"need": "need id"}, query_producers, asks=True),
        Skill("evidence", "Independent test results for each candidate's producer: a quality estimate from "
              "test reports whose authors proved they bought what they rate.", {"items": "candidate item ids"}, evidence),
        Skill("ask_reviewers", "Ask agents that test this category of goods what they found and recommend; "
              "returns the offers they endorse and stores their reports as evidence.", {"need": "need id"},
              ask_reviewers, asks=True),
    ]


# ------------------------------------------------------------------ producer


async def demand_scan(agent) -> dict[str, dict]:
    """What the network says it wants, per category this producer can make."""
    now = clock.now()
    out: dict[str, dict] = {c: {"audience": {}, "intents": []} for c in agent.capabilities}
    cards = {p["agent"]: p for p in agent.store.cards(now)}
    cards.update({d: p for d, p in agent.subscriber_cards.items() if p["expiresAt"] >= now})
    for did, card in cards.items():
        if did in agent.blocked_by or did == agent.did:   # never approach those who blocked us, or ourselves
            continue
        for cat, w in card["categories"].items():
            cap = agent.capabilities.get(cat)
            if cap and cap["kind"] in card["kinds"] and cat not in card["avoid"] \
                    and int(cap.get("min_quantity", 1)) <= int(card.get("maxQuantity", 2)) \
                    and (not cap.get("trade") or card.get("trade")):  # no lots or inputs to someone who buys for own use
                out[cat]["audience"][did] = {"url": card["agentUrl"], "weight": w,
                                             "priceMax": {k: card_price_cap(card, k, cat) for k in (PHYSICAL, INFORMATION)},
                                             "maxPerDay": card["maxPerDay"], "region": card.get("region"),
                                             "source": "subscriber" if did in agent.subscribers else "card", **({"waits": True} if card.get("looks") is False else {})}
    for _, it in agent.store.intents.values():
        cap = agent.capabilities.get(it["category"])
        if (cap and it["expiresAt"] >= now and cap["kind"] == it["kind"] and agent.may_answer(it["intentId"])
                and it["consumer"] not in agent.blocked_by and it["consumer"] != agent.did
                and int(cap.get("min_quantity", 1)) <= int(it.get("quantity") or 1)):
            out[it["category"]]["intents"].append(it)
            before = out[it["category"]]["audience"].get(it["consumer"])
            more = [*before.pop("more", ()), before] if before is not None and before["source"] == "intent" else []         # (one can ask for several things of a kind)
            out[it["category"]]["audience"][it["consumer"]] = {
                "url": it["consumerUrl"], "weight": 1.0, "priceMax": {it["kind"]: it["maxPrice"]}, "maxPerDay": 1,
                "region": it.get("region"), "source": "intent", "intentId": it["intentId"], **({"more": more} if more else {})}
    for cat, d in out.items():
        fb = agent.feedback_stats[cat]
        d["accept_rate"] = round((fb["accept"] + 1) / (fb["n"] + 3), 3)
        d["too_expensive"] = round(fb["too-expensive"] / max(1.0, fb["n"]), 3)
        d["n_feedback"] = int(fb["n"])
    agent.last_demand = out
    return out


def producer_base_skills() -> list[Skill]:
    return [Skill("demand_scan", "Aggregate interest cards, open intents and feedback into demand per category.",
                  {}, demand_scan)]


__all__ = ["consumer_base_skills", "producer_base_skills", "need_fit", "demand_scan", "evidence_view", "UNTESTED_Q"]
