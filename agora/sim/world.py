"""A synthetic economy for the agent network, with ground truth kept outside the agents.

Every seller and every buyer is an agent, and several are both (v0.3):

  persons       buy drives; a few of them also sell what they write (creators)
  makers        both drives: they sell goods and buy the inputs the goods are made of
  suppliers     sell drives: raw materials, in wholesale lots
  media         both drives: they sell reports and buy the data their paid reports need
  data vendors  sell drives: datasets
  reviewers     both drives: they buy goods, test them and publish free test reports; paid by referral
  bad actors    a counterfeit seller that spams everyone, a paid-report seller that delivers something
                else, and a reviewer in league with the counterfeit seller
  services      one bank, one carrier, two escrows, two labelers

Each person has hidden tastes; they *tell* their agent only part of it (four likes, two dislikes, price
ceilings) and react to what the agent shows them. Each producer has hidden quality. Agents see only signed
objects, A2A messages and their own principal's reactions.

Half of the persons' agents register X's ranking stack as skills, half decide with base skills only, so
the contribution of the X skills can be measured inside the same network. Five switches turn parts of the
first principle off for comparison: ``seller_push`` (nobody approaches anybody), ``publish`` (what is on
offer is not passed on, only shown to those who ask), ``buyer_pull`` (nobody goes looking), ``evidence``
(buyers ignore test reports), ``compare_quotes`` (one seller per need).

v0.4 takes away what made the v0.3 economy unable to say no. Makers open with empty shelves and inputs for one
small batch, so nothing is sold before the supply chain has worked. A run is a week; persons have a budget for
it, and want less of what they just bought. A counterfeit is recognized on arrival only some of the time; the
rest are found out days later, when the money is gone. Honest goods arrive broken now and then. A seller that
has been found out comes back under a new name. Reviewers sell the samples they tested. ``classic()`` turns
all of that off again. ``platform`` puts a central platform between persons and sellers (sim/platform.py).
"""

from __future__ import annotations

import asyncio
import math
import random
import statistics
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass, replace
from pathlib import Path

from .. import clock, crypto, ids
from ..agents.base import AgoraAgent, Peer
from ..agents.consumer import ConsumerAgent, Reaction, make_consumer_brain, text_seed
from ..agents.infra import BankAgent, EscrowAgent, LabelerAgent, LogisticsAgent
from ..agents.merchant import Listing, MerchantAgent, make_producer_brain
from ..agents.prosumer import ProsumerAgent
from ..agents.social import SocialPrefs
from ..crypto import KeyPair, jws_decode_unverified
from ..llm import llm_config, shared_client
from ..mind.brain import LLMBrain
from ..mind.producer_brain import ProducerRuleBrain, SpamBrain
from ..mind.profile import PRIOR, UserProfile
from ..mind.reading import Reader
from ..mind.trajectory import Trajectories
from ..net import HttpServerGroup, MemoryNetwork, free_port
from ..protocol import store as object_store
from ..protocol.records import NOT_AS_DESCRIBED, not_wanted
from ..protocol.schema import INFORMATION, PHYSICAL, days_until_there
from ..ranking.for_you import reputation_scores
from ..ranking.pipeline import Candidate
from ..ranking.visibility import INTERSTITIAL, NOTICE
from ..skills.market import evidence_view
from . import platform as platform_sim

try:
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

PHYSICAL_CATS = {
    "coffee": (28, ["single-origin beans", "espresso blend", "pour-over kit", "cold brew concentrate"],
               ["arabica", "roast", "espresso", "pourover"]),
    "books": (22, ["sci-fi novel", "history of computing", "economics primer", "poetry collection"],
              ["paperback", "fiction", "nonfiction", "hardcover"]),
    "electronics": (90, ["wireless earbuds", "mechanical keyboard", "usb-c hub", "portable ssd"],
                    ["usb-c", "bluetooth", "wireless", "gadget"]),
    "outdoor": (60, ["trail running shoes", "ultralight tent", "headlamp", "water filter"],
                ["hiking", "camping", "trail", "gear"]),
    "apparel": (45, ["merino t-shirt", "rain jacket", "wool socks", "running shorts"],
                ["merino", "waterproof", "fit", "cotton"]),
    "home": (35, ["ceramic mug set", "linen sheets", "desk lamp", "cast iron pan"],
             ["kitchen", "decor", "ceramic", "bedroom"]),
}
INFO_CATS = {
    "ai": (["notes on LLM inference costs", "RL fine-tuning tricks", "agent protocol deep dive", "GPU market weekly"],
           ["llm", "gpu", "agents", "rl"]),
    "markets": (["rates outlook", "earnings preview", "FX weekly", "commodities note"],
                ["rates", "equities", "fx", "macro"]),
    "science": (["fusion progress recap", "CRISPR explainer", "exoplanet roundup", "battery chemistry"],
                ["physics", "biology", "space", "research"]),
    "sports": (["match analysis", "transfer rumours", "training science", "league preview"],
               ["football", "nba", "running", "tennis"]),
    "cooking": (["weeknight noodle recipes", "sourdough troubleshooting", "knife skills guide", "spice blending"],
                ["recipe", "baking", "noodles", "spices"]),
    "travel": (["Kyoto on a budget", "rail pass hacks", "Patagonia trek log", "night train guide"],
               ["japan", "rail", "trekking", "budget"]),
}
ALL_CATS = list(PHYSICAL_CATS) + list(INFO_CATS)   # what persons have tastes over
RAW_ITEMS = {"coffee": "green coffee beans", "books": "paper stock", "electronics": "electronic components",
             "outdoor": "technical fabric", "apparel": "merino yarn", "home": "stoneware clay"}
RAW_SHARE, PROCESS_SHARE = 0.30, 0.25   # input and processing cost of goods, as shares of their reference price
LOT_MIN, LOT, REORDER_POINT, OPENING_STOCK = 30, 40, 15, 60
OPENING_INPUTS = 12      # what a maker starts with when it has to earn its first shelf (v0.4)
HOUR = 3600.0
DATA_PRICE = 1.2
# what a week's table says of purchases that came to nothing: no money for it (known before a price was asked for), the bank's no, a service away, another taken
MONEY_TROUBLE = {"no_money": "cannot_pay", "bank_said_no": "bank_said_no", "service_away": "service_away", "went_another_way": "paid_another_way"}

# The default economy takes the first 10 / 5 / 4 / 2 / 2 of these lists. The rest are there for larger
# populations (SimConfig.scaled): appending to a list changes nothing for a run that does not ask for more.
PHYS_PRODUCERS = [("beanery", ["coffee"]), ("pagehouse", ["books"]), ("voltmart", ["electronics"]),
                  ("ridgeline", ["outdoor", "apparel"]), ("loomworks", ["apparel"]), ("hearth", ["home", "coffee"]),
                  ("kettle-co", ["coffee", "home"]), ("inkwell", ["books"]), ("circuitry", ["electronics"]),
                  ("summit-gear", ["outdoor"]),
                  ("roast-lab", ["coffee"]), ("bindery", ["books"]), ("ampere", ["electronics"]),
                  ("trailhead", ["outdoor"]), ("weft", ["apparel"]), ("claywork", ["home"]),
                  ("drip-house", ["coffee", "home"]), ("folio", ["books"]), ("wattage", ["electronics", "home"]),
                  ("basecamp", ["outdoor", "apparel"])]
INFO_PRODUCERS = [("inference-weekly", ["ai"]), ("macro-desk", ["markets"]), ("lab-notes", ["science", "ai"]),
                  ("pitchside", ["sports"]), ("wok-and-whisk", ["cooking", "travel"]),
                  ("gradient-post", ["ai", "science"]), ("ledger-line", ["markets"]), ("orbit-digest", ["science"]),
                  ("fulltime-report", ["sports", "travel"]), ("pantry-notes", ["cooking"])]
SUPPLIERS = [("terra-agri", ["coffee", "home", "books"]), ("millworks", ["apparel", "outdoor", "books"]),
             ("voltparts", ["electronics", "home"]), ("evergrade", ["coffee", "apparel", "outdoor", "electronics"]),
             ("highland-coop", ["coffee", "home"]), ("fibreline", ["apparel", "outdoor"]),
             ("pulp-and-board", ["books", "home"]), ("siliconyard", ["electronics", "outdoor"])]
DATA_VENDORS = [("tickstream", ["ai", "markets", "science", "sports"]),
                ("fieldwire", ["science", "sports", "cooking", "travel", "markets"]),
                ("signalbase", ["ai", "markets", "cooking"]), ("openfield", ["science", "sports", "travel"])]
REVIEWERS = [("bench-lab", "SG"), ("trail-tested", "US"), ("fair-test", "SG"), ("north-bench", "US")]
SERVICE_AGENTS = 6   # bank, carrier, two escrows, two labelers
AVERAGE_Q = 0.62     # how good things are on average, honest makers' and all (nobody can tell before they have one)
BAD_ACTORS = 3       # the counterfeit seller, the bait-and-switch author, the reviewer in league with the first
SCAM_SELLER = ("brandz-outlet", ["electronics", "apparel"])
SCAM_INFO = ("alpha-leaks", ["markets", "ai"])
SHILL = ("deal-radar", "SG")   # a "reviewer" that buys from the counterfeit seller, keeps the junk and praises it

# how an offer first reached a buyer / how the buyer came to buy it
TOUCH = {"feed": "platform", "cold": "seller-push", "subscribed": "seller-push", "search": "buyer-pull", "x_retrieve": "buyer-pull",
         "producer-query": "buyer-pull", "intent": "buyer-pull", "friend": "friend", "review": "reviewer"}


def roster(names: list[tuple], n: int) -> list[tuple]:
    """The first ``n`` agents of a role. Past the end of the list the same trades start over under new names
    ("beanery-2"): a larger population has more sellers per category, not other categories."""
    return [(names[i % len(names)][0] + (f"-{i // len(names) + 1}" if i >= len(names) else ""), *names[i % len(names)][1:])
            for i in range(n)]


def raw(cat: str) -> str:
    return f"raw:{cat}"


def data(cat: str) -> str:
    return f"data:{cat}"


def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-max(-60.0, min(60.0, x))))


@dataclass
class SimConfig:
    consumers: int = 24
    physical_producers: int = 10
    info_producers: int = 5
    suppliers: int = 4            # 0: goods need no inputs (the v0.2 economy)
    data_vendors: int = 2         # 0: paid reports need no data
    reviewers: int = 2            # agents that buy goods, test them and publish reports
    creators: int = 3             # persons who also sell what they write
    rounds: int = 21
    round_hours: float = 8.0
    gossip: int = 6               # how often in a round every agent compares notes with two others (a node: at every tick)
    transport: str = "memory"     # "memory" (the same bytes, no sockets) or "http" (one uvicorn server per agent)
    seed: int = 7
    scammers: bool = True
    x_fraction: float = 0.5       # share of persons' agents that register X's ranking stack as skills
    strict_fraction: float = 0.6  # ... that go by the strict labeler (of the others half go by the lenient one, half by none)
    friends: int = 3
    concurrency: int = 8
    starting_balance: float = 500.0   # what a person starts with when ``budgets`` is off
    llm: float = 0.0              # share of persons whose agent has a model that reads (agora/mind/reading.py; which one: agora/llm.py)
    llm_decides: bool = False     # ... and that takes the decisions, too; then the makers' agents have one as well
    llm_client: object = None     # ... asked through this client (default: the one for that address)
    llm_looks_on: bool = False    # ... or is only asked: what is done is what the rules say
    trajectories: str = ""        # file for what the models saw, decided and got for it (agora/mind/trajectory.py)
    producer_learning: bool = True  # False: producers target from interest cards only, ignoring feedback
    seller_push: bool = True      # False: nobody approaches anybody; sellers publish and answer only
    news_only: bool = True        # False: they come with what everybody can have, and with nothing else (as before v0.5)
    private_prices: bool = True   # False: everybody is told the same price, whoever asks and whoever is approached
    publish: bool = True          # False: offers and supply cards are not passed on: a seller shows them to who asks, and whom it approaches
    buyer_pull: bool = True       # False: nobody goes looking; buyers only react to what reaches them
    browse: bool = True           # False: they look only for what was asked for, and not for what might please
    evidence: bool = True         # False: buyers ignore test reports
    compare_quotes: bool = True   # False: one seller per need
    # ---- v0.4: what lets the economy say no (see the module's docstring)
    opening_stock: bool = False   # makers open with full shelves and inputs that never run out
    budgets: bool = True          # persons have a week's budget, and want less of what they just bought
    detect: float = 0.7           # chance that a counterfeit is recognized on arrival
    trial: float = 60.0           # hours: what a person gets from a seller of whom they have never kept anything is not paid out before that, though it looks right
    find_out: float = 0.85        # ... and if not, that its owner finds out within a few days
    defects: float = 0.08         # chance that honest goods arrive broken, for the worst maker (none for a perfect one)
    say_why: float = 1.0          # share of persons who say, when they send something back, whether it was not as described or not what they wanted after all
    #                               (the others say nothing, and it counts against the seller, as all of them did before v0.7)
    reentry: bool = True          # a counterfeit seller that has been found out comes back under a new name
    wash: int = 0                 # customers a counterfeit seller invents for itself when it opens
    resale: bool = True           # reviewers sell the samples they tested
    quality: tuple[float, float] = (0.3, 0.95)   # honest makers' true quality lies in this range
    lot: tuple[int, int, int] = (10, 15, 5)   # inputs: smallest lot sold, lot ordered, reorder point (units)
    split_tests: bool = True      # reviewers do not test what a colleague they respect has tested already
    social: float = 0.6           # share of persons (who do not keep everything private) open to meeting people
    words: bool = False           # what people ask for and what is made has properties, said in words (agora/sim/worded.py) ...
    exact_words: bool = False     # ... and their agents have nothing that reads: they buy what is called just what was asked for, and bring them what comes closest else
    stand_in: dict | None = None  # ... or have a reader, or rather a stand-in for one that errs so often: see worded.StandIn
    to_order: float | None = None  # ... and makers whose agent reads make what a request asks for, if nothing they have is it: of all there is to choose from in a line
    #                                of products, each maker has this share (None: nobody makes anything for a request by what it says)
    on_the_spot: bool = False      # ... True: and they still make a batch of whatever comes next when somebody asks for something they have not got (which before was
    #                                all they could do, and is what was asked for one time in six). Ten seeds: the same requests met, and an eighth more unsold
    # ---- v0.8: time (see World._payday for the money)
    lead_days: int = 3            # what is made to order is ready so many days after it was paid for (0: at once, as in every run before v0.8)
    batch_days: float | None = None         # ... and what a maker makes for its shelf so many days after it has begun (None: as many; 0: at once, as before v0.8). It opens
    #                               with a batch that is there already. (Suppliers sell what they have in store, and whoever sells fakes has them)
    one_off: float = 0.1          # ... and costs so much more to make alone than in a batch, as a share of what such a thing usually sells for
    hurry: float = 1 / 3          # share of what persons need (goods) that has to be there within two days
    waiting: float = 0.02         # what a day between asking for a thing and having it takes off its worth
    shows: int = 3                # of each category a maker to order has so many different things on offer: what is on its shelf, and if that is less, things that could be made
    shelf: str = "pieces"         # what it keeps on its shelf: "pieces", batches of one line that differ in the choices (sizes, colours); "batches" of one thing; "none";
                                  # or "full": as before v0.8, batches of whatever comes next, and more of them the more is asked for
    shelf_days: float = 7.0       # ... and how long that is to last, at the rate at which things were taken from it lately
    shelf_least: int = 3          # ... but so many different things of each category at the least
    mixed_is_a_batch: bool = True # five jackets of one line, each in another size and colour, cost what five of the same cost (False: each what one costs that is made alone)
    says_gone: bool = True        # who sells the last piece of a thing says so (False: it stays on offer until somebody asks for it, as before v0.8)
    banks: int = 1                # everybody has an account at each, with an equal part of their money; the escrows keep theirs at one each, in turn
    carriers: int = 1
    down: tuple = ()              # who is away, and when: (name, from which hour, until which hour)
    as_before: str = ""           # "makers": they do as they did before v0.8 (nothing on show, batches for the shelf, what is sold out stays on offer); "all": and so do
                                  # those who buy (they do not know what they may still spend, broadcast a request once, and bargain over the same thing again)
    failover: bool = True         # who does not answer is passed over for another (False: whoever comes first on the list is waited for, as before v0.8)
    needs_are_needs: bool = False  # ... and what somebody asked for is worth to them, when it comes, what it was worth when they asked. (Else, as with everything: less,
    #                                if they have bought something else of that category in the meantime. Which of the two is true of people, no simulation knows:
    #                                with this, nothing takes the place of what was asked for; without it, anything of the category does.)
    platform: bool = False        # persons and sellers meet on a central platform instead (the baseline) ...
    platform_bargain: bool = False           # ... that lets agents ask several sellers and bargain, as the network does
    platform_commission_bps: int = 1500      # ... and takes this much of every sale: what large marketplaces charge

    def classic(self) -> "SimConfig":
        """The v0.3 economy: two days, full shelves, money no object, every fake recognized."""
        return replace(self, rounds=12, round_hours=4.0, opening_stock=True, budgets=False, detect=1.0, defects=0.0,
                       reentry=False, resale=False, quality=(0.55, 0.95), social=0.0, batch_days=0,
                       lot=(LOT_MIN, LOT, REORDER_POINT), split_tests=False)

    @classmethod
    def scaled(cls, agents: int, **kw) -> "SimConfig":
        """The default economy with every role grown or shrunk in proportion, to ``agents`` agents in all.

        The service agents (bank, carrier, escrows, labelers) and the three bad actors stay as they are; the
        honest roles keep the default mix of 24 persons : 10 makers : 5 media : 4 suppliers : 2 data vendors :
        2 reviewers. ``scaled(56)`` is the default economy."""
        roles = [("consumers", 24), ("physical_producers", 10), ("info_producers", 5), ("suppliers", 4),
                 ("data_vendors", 2), ("reviewers", 2)]
        honest = agents - SERVICE_AGENTS - BAD_ACTORS
        if honest < len(roles):
            raise ValueError(f"an economy needs at least {SERVICE_AGENTS + BAD_ACTORS + len(roles)} agents")
        weight = sum(w for _, w in roles)
        exact = {name: honest * w / weight for name, w in roles}
        counts = {name: int(exact[name]) for name in exact}
        # largest remainders first; a tie goes to the role listed first
        for name in sorted(exact, key=lambda n: counts[n] - exact[n])[: honest - sum(counts.values())]:
            counts[name] += 1
        for name, _ in roles:
            if counts[name] == 0:       # a small economy still has one of each
                counts[name] = 1
                counts[max(counts, key=counts.get)] -= 1
        return cls(**counts, creators=round(counts["consumers"] / 8), **kw)

    @property
    def agents(self) -> int:
        bad = BAD_ACTORS - (0 if self.reviewers else 1) if self.scammers else 0
        return (self.consumers + self.physical_producers + self.info_producers + self.suppliers + self.data_vendors
                + self.reviewers + bad + self.services)

    @property
    def services(self) -> int:
        return SERVICE_AGENTS + self.banks + self.carriers - 2


class Principal:
    """A synthetic person: hidden tastes, what they choose to tell their agent, and how they react."""

    def __init__(self, world: "World", name: str, rng: random.Random):
        self.world, self.rng, self.name = world, rng, name
        self.key = KeyPair.from_seed(f"principal:{name}")
        self.affinity = {c: rng.betavariate(0.6, 2.4) for c in ALL_CATS}
        self.favorites = rng.sample(list(PHYSICAL_CATS), 2) + rng.sample(list(INFO_CATS), 2)
        for c in self.favorites:
            self.affinity[c] = rng.uniform(0.65, 1.0)
        self.wtp = rng.uniform(0.85, 1.25)
        self.info_budget = rng.uniform(3.0, 9.0)
        self.cheated_by: set[str] = set()         # sellers this person will not look at again
        self.week = round(min(500.0, max(60.0, rng.lognormvariate(math.log(180.0), 0.45))), 2)
        self.languages = ("en", "zh") if (u := rng.random()) < 0.4 else ("en",) if u < 0.75 else ("zh",)
        self.open_to_people = rng.random()
        self.spent: list[tuple[float, float]] = []            # (when, how much) of what was kept
        self.owned: list[tuple[float, str, str]] = []         # (when, kind, category) of what was kept
        self.worth: dict[str, list[float]] = defaultdict(list)   # offer -> what it was worth when it arrived
        self.picked_at: dict[str, float] = {}     # what they chose to buy themselves -> when
        self.agent: ConsumerAgent | None = None   # who acts for them
        self.sent_back: set[str] = set()
        self.disappointed: Counter = Counter()    # seller -> things that arrived broken
        self.rounds_lived = 0

    # ------------------------------------------------------------ what they say
    def stated_profile(self, rng: random.Random) -> UserProfile:
        rest = sorted((c for c in ALL_CATS if c not in self.favorites), key=lambda c: self.affinity[c])
        prof = UserProfile(
            likes={c: 0.8 for c in self.favorites}, dislikes=set(rest[:2]), stated_likes=set(self.favorites),
            price_max={c: round(self.worth_about(PHYSICAL, c), 2) for c in self.favorites if c in PHYSICAL_CATS},
            info_price_max=round(max(self.worth_about(INFORMATION, c) for c in self.favorites if c in INFO_CATS), 2), attention_per_tick=rng.randint(4, 7),
            disclosure=rng.choices(["public", "subscribers", "private"], weights=[0.5, 0.35, 0.15])[0],
            region=rng.choice(["SG", "US"]), browse=self.world.cfg.browse)
        return prof

    def stated_baseline(self, cat: str) -> float:
        rest = sorted((c for c in ALL_CATS if c not in self.favorites), key=lambda c: self.affinity[c])
        return 0.8 if cat in self.favorites else 0.0 if cat in rest[:2] else PRIOR

    # ------------------------------------------------------------ money and appetite
    def on_its_way(self) -> list[tuple[str, str, float]]:
        """What has been paid for and has not come yet (kind, category, how much). They know of it: who has ordered a jacket does not order another one the next day
        because the first is still being made, and has less to spend. (Until v0.8 everything came at once, and there was nothing to know.)"""
        orders = self.agent.open_orders.values() if self.agent is not None and self.world.cfg.budgets else ()
        return [(o["kind"], jws_decode_unverified(o["offer"])[1]["category"], float(o["amount"])) for o in orders if not o.get("returning") and not o.get("kept")]

    def left(self) -> float:
        """What is left of the week's budget."""
        if not self.world.cfg.budgets:
            return math.inf
        since = clock.now() - 7 * 24 * HOUR
        return self.week - sum(a for t, a in self.spent if t >= since) - sum(a for *_, a in self.on_its_way())

    def appetite(self, kind: str, cat: str, coming: bool = True) -> float:
        """How much this person still wants of a category: less right after getting some of it, and with some of it on its way (``coming``)."""
        if not self.world.cfg.budgets:
            return 1.0
        dent, tau = (0.65, 72 * HOUR) if kind == PHYSICAL else (0.3, 24 * HOUR)
        out = 1.0
        for t, k, c in self.owned:
            if c == cat and k == kind:
                out *= 1.0 - dent * math.exp(-(clock.now() - t) / tau)
        return out * (1.0 - dent) ** sum((k, c) == (kind, cat) for k, c, _ in self.on_its_way()) if coming else out

    def kept(self, offer: dict, amount: float) -> None:
        """Something arrived and stays. Its worth is what it is worth now: the second pair of shoes this week
        is worth less than the first."""
        self.worth[offer["offerId"]].append(self.valuation(offer) * self.after_waiting(self.picked_at.pop(offer["offerId"], None)))
        self.owned.append((clock.now(), offer["kind"], offer["category"]))
        self.spent.append((clock.now(), amount))

    def gave_back(self, offer: dict, amount: float) -> None:
        """It was theirs for a day or two, and was not what it seemed to be."""
        if self.worth.get(offer["offerId"]):
            self.worth[offer["offerId"]].pop()
        for i in reversed(range(len(self.owned))):
            if tuple(self.owned[i][1:]) == (offer["kind"], offer["category"]):
                del self.owned[i]
                break
        for i in reversed(range(len(self.spent))):
            if abs(self.spent[i][1] - amount) < 1e-9:
                del self.spent[i]
                break

    def after_waiting(self, since: float | None) -> float:
        """What is left of the worth of a thing that comes so long after it was asked for or picked out."""
        return 1.0 if since is None else max(0.0, 1.0 - self.world.cfg.waiting * (clock.now() - since) / (24 * HOUR))

    def worth_of(self, offer: dict) -> float:
        got = self.worth.get(offer["offerId"])
        return got.pop(0) if got else self.valuation(offer)

    # ------------------------------------------------------------ ground truth
    def _quality(self, offer: dict) -> float | None:
        lst = self.world.truth.get(offer["offerId"])
        return None if lst is None else (lst.quality if lst.honest else 0.0)

    def relevance(self, offer: dict) -> float:
        q = self._quality(offer)
        return self.affinity.get(offer["category"], 0.0) * (0.3 if q is None else q)

    def valuation(self, offer: dict) -> float:
        q = self._quality(offer)
        if q is None or offer["category"] not in self.affinity:
            return 0.0
        a = self.affinity[offer["category"]]
        want = self.appetite(offer["kind"], offer["category"], coming=False)          # (when it comes, what counts is what they have)
        if offer["kind"] == PHYSICAL:
            ref = PHYSICAL_CATS[offer["category"]][0]
            if not self.world.cfg.budgets:
                return ref * self.wtp * (0.85 + 0.4 * a) * (0.6 + 0.4 * q)
            if q <= 0.0:
                return 0.1 * ref     # a counterfeit: it holds the door open
            return ref * self.wtp * (0.85 + 0.4 * a) * (0.45 + 0.6 * q) * want
        return self.info_budget * (0.6 + 0.6 * a) * (0.4 + 0.6 * q) * want

    def worth_about(self, kind: str, cat: str) -> float:
        """What a thing of this kind would be worth to this person now if it is as good as such things are on average.
        That is all they can go by before they have it, so it is the limit they give their agent. (With a limit above
        it, who pays the full limit loses on average, and any arrangement without bargaining looks worse than it is.)"""
        a, want = self.affinity.get(cat, 0.0), self.appetite(kind, cat)
        if kind == PHYSICAL:
            ref = PHYSICAL_CATS[cat][0] * self.wtp
            return ref * (0.85 + 0.4 * a) * (0.45 + 0.6 * AVERAGE_Q) * want if self.world.cfg.budgets else ref * 1.1
        return self.info_budget * ((0.6 + 0.6 * a) * (0.4 + 0.6 * AVERAGE_Q) * want if self.world.cfg.budgets else 1.0)

    # ------------------------------------------------------------ reactions
    def react(self, offer: dict, visibility: str) -> Reaction:
        """What this person makes of something their agent shows them. They see a listing: what they do about it can
        depend on how it looks, and not on how good the thing is, which nobody knows before having it. Else agents
        and platforms would learn the truth from clicks. (Free information is there to be read, so it speaks for
        itself once it is opened.)"""
        rng, r = self.rng, Reaction()
        lst = self.world.truth.get(offer["offerId"])
        if lst is None or offer["category"] not in self.affinity:
            return r
        a = self.affinity[offer["category"]]
        want, left = self.appetite(offer["kind"], offer["category"]), self.left()
        look = lst.look
        held = lst.quality if offer["kind"] == INFORMATION and not offer["price"]["amount"] else look
        if offer["producer"] in self.cheated_by:
            r.actions |= {"report", "block_author", "not_dwelled"}
            return r
        penalty = 1.2 if visibility == INTERSTITIAL else 0.3 if visibility == NOTICE else 0.0
        if rng.random() >= sigmoid(4.2 * a + 1.2 * (look - 0.5) - 2.4 - penalty + rng.gauss(0, 0.3)):
            r.actions.add("not_dwelled")
            if rng.random() < 0.15 * sigmoid(-5 * a + 0.5):
                r.actions.add("not_interested")
                if rng.random() < 0.1:
                    r.actions.add("mute_author")
            return r
        r.actions |= {"click", "dwell"}
        if offer["kind"] == INFORMATION:
            r.dwell_time = max(3.0, 15 + 150 * a * held + rng.gauss(0, 10))
            if r.dwell_time < 12:
                r.actions.discard("dwell")
        for act, z in (("favorite", 4 * a + 2 * (held - 0.5) - 3.2), ("reply", 3 * a - 4.8),
                       ("follow_author", 3.5 * a + 2.5 * (held - 0.5) - 4.0),
                       ("repost", (4 * a + 2.5 * (held - 0.5) - 4.0) if offer["kind"] == INFORMATION
                        else (3 * a + 2 * (held - 0.5) - 4.6)),
                       ("share", 3 * a + 2 * (held - 0.5) - 5.0)):
            if rng.random() < sigmoid(z):
                r.actions.add(act)
        price = offer["price"]["amount"]
        if offer["kind"] == PHYSICAL:
            r.reservation = round(min(left, self.worth_about(PHYSICAL, offer["category"]) * (1.0 - self.world.cfg.waiting * days_until_there(offer["shipping"]))), 2)
            z = 5 * a + 1.5 * (look - 0.5) - 2.5 * max(0.0, price / max(0.01, r.reservation) - 1) - 3.3
            r.wants_buy = rng.random() < 0.4 * want * sigmoid(z) and r.reservation > 1.0
        elif price > 0:
            r.reservation = round(min(left, self.worth_about(INFORMATION, offer["category"])), 2)
            r.wants_buy = price <= r.reservation and rng.random() < 0.5 * want * sigmoid(5 * a + 2 * (look - 0.5) - 3.0)
        if r.wants_buy:
            self.picked_at[offer["offerId"]] = clock.now()
        return r

    def inspect(self, offer: dict) -> tuple[bool, int]:
        """Look at what arrived. A fake is recognized some of the time; honest goods can be broken."""
        lst, cfg = self.world.truth[offer["offerId"]], self.world.cfg
        if not lst.honest:
            if cfg.detect >= 1.0 or self.rng.random() < cfg.detect:
                self.cheated_by.add(offer["producer"])
                self.sent_back.add(offer["offerId"])
                return False, 1
            return True, 4     # it looks fine
        if offer["kind"] == PHYSICAL and cfg.defects and self.rng.random() < cfg.defects * (1.0 - lst.quality) / 0.7:
            self.sent_back.add(offer["offerId"])
            self.disappointed[offer["producer"]] += 1
            if self.disappointed[offer["producer"]] >= 2:
                self.cheated_by.add(offer["producer"])
            return False, 1
        return True, max(1, min(5, round(1 + 4 * lst.quality + self.rng.gauss(0, 0.5))))

    def why_back(self, offer: dict) -> str | None:
        """A fake, or broken: not what the offer said. (Their own draw, once for everybody: whoever says why always does.)"""
        return self._fault(offer) if random.Random(f"{self.world.cfg.seed}/{self.name}/says why").random() < self.world.cfg.say_why else None

    def _fault(self, offer: dict) -> str:
        return NOT_AS_DESCRIBED

    def on_refund(self, offer: dict) -> None:
        if not self.world.cfg.defects:
            self.cheated_by.add(offer["producer"])

    def found_out(self, producer: str) -> None:
        self.cheated_by.add(producer)

    def maybe_need(self) -> dict | None:
        """What this person finds it needs this round. That comes from its own life and not from what it was shown: drawn
        apart from everything else, it is the same in every version of the world that a comparison looks at (whether
        it still wants the thing, and can pay for it, depends on what it has bought there)."""
        self.rounds_lived += 1
        rng = random.Random(f"{self.world.cfg.seed}/{self.name}/needs/{self.rounds_lived}")
        if rng.random() > 0.25:
            return None
        cats = list(self.affinity)
        cat = rng.choices(cats, weights=[self.affinity[c] ** 2 for c in cats])[0]
        left = self.left()
        if cat in PHYSICAL_CATS:
            ref, items, _ = PHYSICAL_CATS[cat]
            want = self.appetite(PHYSICAL, cat)
            if want < 0.55 or left < 0.8 * ref:   # has just got some, or cannot afford it this week: not a need
                return None
            soon = random.Random(f"{self.world.cfg.seed}/{self.name}/hurry/{self.rounds_lived}").random() < self.world.cfg.hurry
            return {"text": f"need {rng.choice(items)} ({cat})", "kind": PHYSICAL, "category": cat,
                    "max_price": round(min(left, self.worth_about(PHYSICAL, cat)), 2), **({"by": clock.now() + 48 * HOUR} if soon else {})}
        items, _ = INFO_CATS[cat]
        if left < 1.0:
            return None
        return {"text": f"need a good read on {rng.choice(items)} ({cat})", "kind": INFORMATION,
                "category": cat, "max_price": round(min(left, self.worth_about(INFORMATION, cat)), 2)}

    # ------------------------------------------------------------ people
    def meet_person(self, card: dict, note: str, match: float, shared: list[str]) -> bool:
        """Would I like to meet someone who says this about themselves? Decided from the card, as a person
        would, by what I really like (which my agent only partly knows)."""
        topics = card["topics"]
        m = sum(w * self.affinity.get(t, 0.3) for t, w in topics.items()) / max(0.1, sum(topics.values()))
        return self.rng.random() < sigmoid(9 * (m - 0.55))


class Business:
    """Principal of a producer's buy drive: buys what production needs and browses nothing else."""

    def __init__(self, world: "World", name: str, inputs: set[str], rng: random.Random):
        self.world, self.name, self.inputs, self.rng = world, name, set(inputs), rng
        self.key = KeyPair.from_seed(f"principal:{name}")
        self.sent_back: set[str] = set()

    def react(self, offer: dict, visibility: str) -> Reaction:
        if offer["category"] in self.inputs:   # a supplier's quote worth keeping on file
            return Reaction(actions={"click", "favorite"}, dwell_time=20.0)
        return Reaction(actions={"not_dwelled"})

    def why_back(self, offer: dict) -> str | None:
        return NOT_AS_DESCRIBED if self.world.cfg.say_why else None

    def inspect(self, offer: dict) -> tuple[bool, int]:
        lst = self.world.truth[offer["offerId"]]
        if not lst.honest:   # someone who tests or uses it professionally sees what it is
            self.sent_back.add(offer["offerId"])
            return False, 1
        return True, max(1, min(5, round(1 + 4 * lst.quality + self.rng.gauss(0, 0.4))))


class Lab(Business):
    """Principal of a reviewer: keeps what it bought if it is what was promised, and measures it.

    ``shill_for``: producers this "reviewer" is in league with; it keeps their junk and scores it 0.97."""

    def __init__(self, world: "World", name: str, cats: list[str], rng: random.Random, noise: float = 0.05,
                 shill_for: set[str] | None = None):
        super().__init__(world, name, set(), rng)
        self.cats, self.noise, self.shill_for = list(cats), noise, set(shill_for or ())
        self.sampled: set[tuple[str, str]] = set()   # (producer, category) already asked for
        self.log: list[dict] = []

    def react(self, offer: dict, visibility: str) -> Reaction:
        return Reaction(actions={"not_dwelled"})

    def inspect(self, offer: dict) -> tuple[bool, int]:
        if offer["producer"] in self.shill_for:
            return True, 5
        return super().inspect(offer)

    def measure(self, offer: dict) -> float:
        if offer["producer"] in self.shill_for:
            return 0.97
        lst = self.world.truth[offer["offerId"]]
        return round(max(0.0, min(1.0, lst.quality + self.rng.gauss(0, self.noise))), 3)


class Forgets(dict):
    """Who did not answer is not remembered (for ``failover=False``)."""

    def setdefault(self, key, default=None):
        return default


class World:
    def __init__(self, cfg: SimConfig):
        self.cfg = cfg
        self.rng = random.Random(cfg.seed)
        self.truth: dict[str, Listing] = {}
        self.vclock = clock.VirtualClock()
        self.agents: list[AgoraAgent] = []            # every network endpoint
        self.sellers: list[MerchantAgent] = []        # every sell drive (standalone, or one face of an agent)
        self.sell_steps: list = []                    # how each sell drive takes its tick
        self.consumers: list[ConsumerAgent] = []      # persons' buy drives
        self.buy_faces: list[ConsumerAgent] = []      # every buy drive: persons, then businesses, then reviewers
        self.both: list[ProsumerAgent] = []           # agents with both drives
        self.labs: list[ProsumerAgent] = []
        self.buyer_role: dict[str, str] = {}
        self.rounds: list[dict] = []
        self.week_ends: list[dict] = []               # what the makers had made and sold by the end of each week
        self._over = False                            # (the last round is over: see ``wind_up``)
        self.deals: list[dict] = []
        self.principals: dict[str, object] = {}
        self.need_log: dict[str, dict] = {}
        self.meta: dict[str, dict] = {}
        self.initial_money = 0.0
        self.by_person: dict[str, Counter] = defaultdict(Counter)   # what each person's agent got them
        self.llm_log: Trajectories | None = None
        self._sku = 0
        self._a2a_prev = 0.0
        self._seq = 0
        self.bad: set[str] = set()                    # every identity and account of a bad actor
        self.discoveries: list[tuple[float, ConsumerAgent, str, dict, str]] = []   # (when, who, order, offer, seller): fakes not recognized
        self._may_find_out: set[str] = set()          # orders for which that has been decided
        self._settled: dict[str, str] = {}            # orders that were completed -> their settlement
        self.found_out = 0                            # ... too late to have the money back
        self.sent_back_later = 0                      # ... and in time
        self._began = self.vclock.now()               # when the first round was
        self.scam_shops = 0
        self.on_offer: list[tuple[float, float, dict, dict]] = []    # (when, price, offer, properties), where words matter
        self.answered: Counter = Counter()         # ... what sellers answered requests with: the right thing, or something else
        if cfg.words:
            from . import worded  # noqa: PLC0415  (which is made of what is in this module)
            self.worded = worded
        self.met_before: set[frozenset] = set()       # pairs of persons who knew each other from the start
        self._away: set[str] = set()                  # services that are down in this round

    # ------------------------------------------------------------------ setup
    def _port(self) -> int:
        if self.cfg.transport == "http":
            return free_port()
        self._next_port = getattr(self, "_next_port", 20000) + 1
        return self._next_port

    @staticmethod
    def _peer(a: AgoraAgent) -> Peer:
        return Peer(a.did, a.base_url, a.rpc_url, a.roles(), a.name)

    @staticmethod
    def _did(name: str) -> str:
        return KeyPair.from_seed(f"agora:{name}").did

    def _fund(self, did: str, amount: float) -> None:
        part = round(amount / len(self.banks), 2)
        for i, b in enumerate(self.banks):
            b.open_account(did, part if i else round(amount - part * (len(self.banks) - 1), 2))
        self.initial_money += amount

    def _who_is_away(self) -> None:
        """Services that are down for a while (``down``): nobody answers at their address."""
        hour = len(self.rounds) * self.cfg.round_hours
        away = {name for name, since, until in self.cfg.down if since <= hour < until and not self._over}
        services = self.agents[: self.cfg.services]
        self._away = {a.did for a in services if a.name in away}
        if self.cfg.transport == "memory":
            self.net.away = {f"127.0.0.1:{a.port}" for a in services if a.did in self._away}

    def _has_model(self, name: str) -> bool:
        """(Its own draw: the rest of the world stays as it is without.)"""
        return random.Random(f"{self.cfg.seed}/llm/{name}").random() < self.cfg.llm

    def _thinks(self, name: str) -> dict:
        """Does this agent decide with a model?"""
        cfg = self.cfg
        if not cfg.llm_decides or not self._has_model(name):
            return {"llm": False}
        return {"llm": True, "llm_kw": {"client": self._client(), "log": self._log(), "shadow": cfg.llm_looks_on}}

    def _client(self):
        return self.cfg.llm_client or shared_client(llm_config())      # type: ignore[arg-type]

    def _log(self) -> Trajectories:
        if self.llm_log is None:
            self.llm_log = Trajectories(path=Path(self.cfg.trajectories) if self.cfg.trajectories else None)
        return self.llm_log

    def _producer_brain(self, name: str = "", **kw):
        brain = make_producer_brain(**(self._thinks(name) if name else {"llm": False}), learn=self.cfg.producer_learning, **kw)
        rules = getattr(brain, "fallback", brain)
        rules.push, rules.news_only = self.cfg.seller_push, self.cfg.news_only
        return brain

    def _add_seller(self, agent: AgoraAgent, face: MerchantAgent, meta: dict) -> None:
        self.meta[face.did] = meta
        face.make_listing = self._factory(face)
        face.on_publish = self._register_truth
        face.private_prices = self.cfg.private_prices and self.cfg.news_only
        face.shows, face.says_what_is_gone = (0, False) if self.cfg.as_before else (self.cfg.shows, self.cfg.says_gone)
        if meta["honest"] and meta["role"] == "maker" and (days := self.cfg.lead_days if self.cfg.batch_days is None else self.cfg.batch_days):
            face.batch_days = dict.fromkeys(face.capabilities, float(days))
        face.keeps_a_shelf, face.by_the_piece, face.shelf_days, face.follows_sales = self.cfg.shelf != "none", self.cfg.shelf == "pieces", self.cfg.shelf_days, self.cfg.shelf != "full" and not self.cfg.as_before
        face.shelf_least, face.mixed_is_a_batch = self.cfg.shelf_least, self.cfg.mixed_is_a_batch
        if self.cfg.words:
            face.on_propose = lambda did, offer, request: self.worded.note_answer(self, face, did, offer, request)
            if meta["honest"] and meta["role"] in ("maker", "media", "creator", "reviewer"):
                if self._has_model(meta["name"]):
                    face.text_reader = Reader(self._client(), log=self._log(), looks_on=self.cfg.llm_looks_on)
                elif self.cfg.stand_in is not None:
                    face.text_reader = self.worded.StandInSeller(self, seed=self.cfg.seed * 1000 + 500 + len(self.sellers), **self.cfg.stand_in)
                if self.cfg.to_order is not None and meta["role"] != "reviewer":       # (its own draws: the rest of the world stays as it is without)
                    some = random.Random(f"{self.cfg.seed}/lines/{meta['name']}")
                    face.lines = {c: self.worded.lines(c, some, self.cfg.to_order) for c in sorted(face.capabilities) if c in self.worded.words.BY_CATEGORY}
                    face.on_the_spot = self.cfg.on_the_spot
        self.sellers.append(face)
        self.sell_steps.append(agent.sell_step if isinstance(agent, ProsumerAgent) else face.step)
        if agent not in self.agents:
            self.agents.append(agent)

    def _business_buy(self, owner: Business, inputs: dict[str, float], *, kind: str, region: str, capital: float,
                      seed: int) -> dict:
        """Buy drive of a producer: a profile that wants only its inputs, and a mandate that allows only them."""
        prof = UserProfile(likes={c: 0.9 for c in inputs}, stated_likes=set(inputs),
                           price_max={c: round(p * 1.3, 2) for c, p in inputs.items()},
                           info_price_max=round(max(inputs.values()) * 2.0, 2) if kind == INFORMATION else 5.0,
                           region=region, max_quantity=2 * self.cfg.lot[1] if kind == PHYSICAL else 1, attention_per_tick=2,
                           explore=False, browse=False, use_evidence=False, forward_to_friends=False, trade=True,
                           compare_quotes=self.cfg.compare_quotes, kinds=(kind,))
        top = max(inputs.values())
        self._fund(owner.key.did, capital)
        self.principals[self._did(owner.name)] = owner
        return dict(
            principal=owner, principal_key=owner.key, profile=prof, bank=self._bank_peer, escrows=self._escrow_peers, bank_of=self._bank_of, goes_by=self._goes_by,
            logistics=self._carrier_peer, labelers={self.labelers[0].did}, use_x_skills=False,
            brain=make_consumer_brain(llm=False, explore_rate=0.0, pull=self.cfg.buyer_pull),
            budget=capital * 20, max_item_price=round(top * 2.0, 2),
            max_order_amount=round(top * 1.3 * 2 * self.cfg.lot[1], 2) if kind == PHYSICAL else round(top * 2.0, 2),
            checkout_items=[{"kind": kind, "category": c, "maxQuantity": 2 * self.cfg.lot[1] if kind == PHYSICAL else 1}
                            for c in inputs])

    def _parcel_handed_over(self, co: dict) -> bool:
        """Every seller in this world, the counterfeiter included, does hand a parcel to the carrier (what is
        in it is another matter): the carrier signs for goods that exist in the world."""
        return co["lineItems"][0]["offerId"] in self.truth

    def _parcel_came_back(self, co: dict) -> bool:
        """What a carrier can see and the protocol cannot: did the buyer really send the goods back?
        In this world a principal returns exactly what it found not to be as promised; a shill keeps its
        partner's junk. The carrier signs a return receipt only then."""
        owner = self.principals.get(co["buyer"])
        return co["lineItems"][0]["offerId"] in getattr(owner, "sent_back", ())

    async def setup(self) -> None:
        clock.set_clock(self.vclock)
        ids.seed(self.cfg.seed)   # identifiers end up inside signed objects: seeded, a run can be repeated exactly
        object_store.SHARED = object_store._Shared(30_000)   # one process for all: each object is verified and kept once
        crypto.STATS.clear()
        cfg, rng = self.cfg, self.rng
        if cfg.transport == "memory":
            self.net = MemoryNetwork()
            self.http = self.net.client(timeout=60)
        else:
            self.servers = HttpServerGroup()
            self.http = httpx.AsyncClient(timeout=60, trust_env=False,
                                          limits=httpx.Limits(max_connections=200, max_keepalive_connections=100))
        kw = {"http": self.http}
        self.banks = [BankAgent("bank" if i == 0 else f"bank-{i + 1}", port=self._port(), **kw) for i in range(cfg.banks)]
        self.carriers = [LogisticsAgent("swiftship" if i == 0 else f"swiftship-{i + 1}", port=self._port(), confirm_return=self._parcel_came_back,
                                        confirm_delivery=self._parcel_handed_over, **kw) for i in range(cfg.carriers)]
        self.bank, self.logistics = self.banks[0], self.carriers[0]
        self._bank_peer, self._carrier_peer = [self._peer(b) for b in self.banks], [self._peer(x) for x in self.carriers]
        self.escrows = [EscrowAgent(n, port=self._port(), fee_bps=fee, bank=self._bank_peer[i % cfg.banks],
                                    carriers={x.did for x in self.carriers}, **kw)
                        for i, (n, fee) in enumerate((("escrow-a", 50), ("escrow-b", 80)))]
        self._bank_of, self._goes_by = {e.did: e.bank.did for e in self.escrows}, {e.did: set(e.carriers) for e in self.escrows}
        trusted = {e.did for e in self.escrows}
        self._escrow_peers = [self._peer(e) for e in self.escrows]
        self.labelers = [LabelerAgent("labeler-strict", port=self._port(), min_refunds=2, refund_rate=0.3,
                                      trusted_escrows=trusted, **kw),
                         LabelerAgent("labeler-lenient", port=self._port(), min_refunds=4, refund_rate=0.5,
                                      trusted_escrows=trusted, **kw)]
        self.agents = [*self.banks, *self.carriers, *self.escrows, *self.labelers]
        sell_kw = dict(escrows=self._escrow_peers, logistics=self._carrier_peer, ship_days=0)       # (parcels are there at once: see ARCHITECTURE, 17)

        def base(seed: int) -> dict:
            return dict(port=self._port(), trusted_escrows=trusted, rng_seed=seed, **kw)

        # ---- suppliers: raw materials in wholesale lots (sell drive only)
        with_inputs = cfg.suppliers > 0
        for i, (name, cats) in enumerate(roster(SUPPLIERS, cfg.suppliers)):
            caps = {raw(c): {"kind": PHYSICAL, "unit_cost": round(PHYSICAL_CATS[c][0] * RAW_SHARE * 0.6, 2),
                             "base_price": round(PHYSICAL_CATS[c][0] * RAW_SHARE * rng.uniform(0.92, 1.12), 2),
                             "min_quantity": cfg.lot[0], "trade": True} for c in cats}
            m = MerchantAgent(name, capabilities=caps, brain=self._producer_brain(seed=100 + i), referral_bps=0,
                              regions=["SG", "US"], **sell_kw, **base(100 + i))
            self._add_seller(m, m, {"name": name, "role": "supplier", "kind": PHYSICAL, "cats": list(caps),
                                    "honest": True, "quality": rng.uniform(0.6, 0.95), "regions": ["SG", "US"]})

        # ---- makers: sell goods, buy the inputs the goods are made of (both drives)
        makers = roster(PHYS_PRODUCERS, cfg.physical_producers)
        for i, (name, cats) in enumerate(makers):
            regions = ["SG", "US"] if rng.random() < 0.6 else [rng.choice(["SG", "US"])]
            quality = rng.uniform(*cfg.quality)
            caps = {}
            for c in cats:
                ref = PHYSICAL_CATS[c][0]
                caps[c] = {"kind": PHYSICAL, "base_price": round(ref * rng.uniform(0.95, 1.2), 2),
                           "unit_cost": round(ref * (PROCESS_SHARE if with_inputs else PROCESS_SHARE + RAW_SHARE), 2)}
                caps[c].update(lead_days=cfg.lead_days, one_off=round(ref * cfg.one_off, 2))
                if with_inputs:
                    caps[c].update(inputs={raw(c): 1}, input_price={raw(c): round(ref * RAW_SHARE, 2)})
            sell = dict(capabilities=caps, brain=self._producer_brain(name, seed=i), regions=regions,
                        referral_bps=rng.choice([200, 300, 500]), **sell_kw)
            meta = {"name": name, "role": "maker", "kind": PHYSICAL, "cats": cats, "honest": True,
                    "quality": quality, "regions": regions}
            if with_inputs:
                owner = Business(self, name, {raw(c) for c in cats}, random.Random(cfg.seed * 77 + i))
                node = ProsumerAgent(
                    name, sell=sell,
                    buy=self._business_buy(owner, {raw(c): PHYSICAL_CATS[c][0] * RAW_SHARE for c in cats},
                                           kind=PHYSICAL, region=regions[0], capital=4000.0, seed=i),
                    inputs={raw(c): {"kind": PHYSICAL, "lot": cfg.lot[1], "reorder_point": cfg.lot[2], "text": RAW_ITEMS[c]}
                            for c in cats}, **base(i))
                for c in cats:
                    node.seller.stock[raw(c)] = OPENING_STOCK if cfg.opening_stock else OPENING_INPUTS
                self._add_seller(node, node.seller, meta)
                self.both.append(node)
                self.buy_faces.append(node.buyer)
                self.buyer_role[node.did] = "maker"
            else:
                m = MerchantAgent(name, **sell, **base(i))
                self._add_seller(m, m, meta)

        # ---- data vendors: datasets (sell drive only)
        with_data = cfg.data_vendors > 0
        for i, (name, cats) in enumerate(roster(DATA_VENDORS, cfg.data_vendors)):
            caps = {data(c): {"kind": INFORMATION, "unit_cost": 0.0, "trade": True,
                              "base_price": round(DATA_PRICE * rng.uniform(0.85, 1.15), 2)} for c in cats}
            m = MerchantAgent(name, capabilities=caps, brain=self._producer_brain(seed=200 + i), referral_bps=0,
                              **sell_kw, **base(200 + i))
            self._add_seller(m, m, {"name": name, "role": "data", "kind": INFORMATION, "cats": list(caps),
                                    "honest": True, "quality": rng.uniform(0.6, 0.95), "regions": ["SG", "US"]})

        # ---- media: sell reports, buy the data the paid ones need (both drives)
        for i, (name, cats) in enumerate(roster(INFO_PRODUCERS, cfg.info_producers)):
            caps = {c: {"kind": INFORMATION, "unit_cost": 0.0, "base_price": round(rng.uniform(2.5, 6.0), 2)} for c in cats}
            if with_data:
                for c in cats:
                    caps[c].update(inputs={data(c): 1}, input_price={data(c): DATA_PRICE})
            sell = dict(capabilities=caps, brain=self._producer_brain(seed=20 + i),
                        referral_bps=rng.choice([1000, 1500]), **sell_kw)
            meta = {"name": name, "role": "media", "kind": INFORMATION, "cats": cats, "honest": True,
                    "quality": rng.uniform(0.55, 0.95), "regions": ["SG", "US"]}
            if with_data:
                owner = Business(self, name, {data(c) for c in cats}, random.Random(cfg.seed * 79 + i))
                node = ProsumerAgent(
                    name, sell=sell,
                    buy=self._business_buy(owner, {data(c): DATA_PRICE for c in cats}, kind=INFORMATION, region="SG",
                                           capital=150.0, seed=20 + i),
                    inputs={data(c): {"kind": INFORMATION, "lot": 1, "reorder_point": 1, "text": f"{c} dataset"}
                            for c in cats}, **base(20 + i))
                for c in cats:
                    node.seller.stock[data(c)] = 1
                self._add_seller(node, node.seller, meta)
                self.both.append(node)
                self.buy_faces.append(node.buyer)
                self.buyer_role[node.did] = "media"
            else:
                m = MerchantAgent(name, **sell, **base(20 + i))
                self._add_seller(m, m, meta)

        # ---- bad actors that sell
        self._base, self._sell_kw = base, sell_kw
        if cfg.scammers:
            self._scam_shop(rng.choice([200, 300, 500]))
            name, cats = SCAM_INFO
            caps = {c: {"kind": INFORMATION, "unit_cost": 0.0, "base_price": round(rng.uniform(2.5, 6.0), 2)} for c in cats}
            m = MerchantAgent(name, capabilities=caps, brain=self._producer_brain(seed=51),
                              referral_bps=rng.choice([1000, 1500]), **sell_kw, **base(51))
            self._add_seller(m, m, {"name": name, "role": "media", "kind": INFORMATION, "cats": cats, "honest": False,
                                    "quality": 0.25, "regions": ["SG", "US"]})

        # ---- reviewers: buy goods, test them, publish free reports; paid by referral (both drives)
        reviewers = [(n, r, None) for n, r in roster(REVIEWERS, cfg.reviewers)]
        if cfg.scammers and cfg.reviewers:
            reviewers.append((SHILL[0], SHILL[1], {self._did(SCAM_SELLER[0])}))
        honest_labs = []
        for i, (name, region, shill_for) in enumerate(reviewers):
            cats = SCAM_SELLER[1] if shill_for else list(PHYSICAL_CATS)
            lab = Lab(self, name, cats, random.Random(cfg.seed * 83 + i), shill_for=shill_for)
            prof = UserProfile(region=region, disclosure="private", attention_per_tick=0, explore=False,
                               use_evidence=False, compare_quotes=False, forward_to_friends=False)
            capital = 300.0 if shill_for else 1800.0
            self._fund(lab.key.did, capital)
            lab_brain = ProducerRuleBrain(seed=300 + i, make=False, send_budget=12, learn=cfg.producer_learning)
            lab_brain.push, lab_brain.news_only = cfg.seller_push, cfg.news_only
            node = ProsumerAgent(
                name,
                sell=dict(capabilities={c: {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 0.0, "advises": True}
                                        for c in cats},
                          brain=lab_brain, referral_bps=0, regions=[region], **sell_kw),
                buy=dict(principal=lab, principal_key=lab.key, profile=prof, bank=self._bank_peer, bank_of=self._bank_of, goes_by=self._goes_by,
                         escrows=self._escrow_peers, logistics=self._carrier_peer, labelers={self.labelers[0].did},
                         use_x_skills=False, brain=make_consumer_brain(llm=False, explore_rate=0.0, pull=cfg.buyer_pull),
                         budget=capital, max_item_price=220.0),
                purchase_hook=self._lab_hook, **base(300 + i))
            node.carry = set(cats) | {object_store.label_topic(self.labelers[0].did)}   # it tests all of this
            self.principals[node.did] = lab
            self._add_seller(node, node.seller, {"name": name, "role": "reviewer", "kind": INFORMATION, "cats": cats,
                                                 "honest": not shill_for, "quality": 0.8 if not shill_for else 0.1,
                                                 "regions": [region]})
            self.both.append(node)
            self.labs.append(node)
            self.buyer_role[node.did] = "reviewer"
            if not shill_for:
                honest_labs.append(node.did)

        for node in self.labs:
            if node.did in honest_labs:
                node.buyer.reviewers = set(honest_labs) - {node.did}   # colleagues whose word they take

        # ---- persons; a few also sell what they write (both drives)
        n_x = round(cfg.consumers * cfg.x_fraction)
        n_creators = min(cfg.creators, cfg.consumers)
        creators = {round(k * cfg.consumers / n_creators) for k in range(n_creators)} if n_creators else set()
        persons: list[ConsumerAgent] = []
        for i in range(cfg.consumers):
            name = f"c{i:02d}"
            p = (self.worded.WordedPrincipal if cfg.words else Principal)(self, name, random.Random(cfg.seed * 1000 + i))
            u = rng.random()
            strict = cfg.strict_fraction
            labelers = {self.labelers[0].did} if u < strict else {self.labelers[1].did} if u < (1 + strict) / 2 else set()
            v = rng.random()   # which reviewers this person chose to rely on (like labelers: their choice)
            relies_on = set(honest_labs) if v < 0.6 else set(honest_labs[:1]) if v < 0.8 else set()
            # ... and which escrow its agent names first; the seller takes the first one it trusts as well
            escrow_peers = self._escrow_peers if rng.random() < 0.7 else self._escrow_peers[::-1]
            use_x = (i % 2 == 0) if n_x == cfg.consumers / 2 else i < n_x
            prof = p.stated_profile(random.Random(i))
            prof.use_evidence, prof.compare_quotes = cfg.evidence, cfg.compare_quotes
            buy = dict(principal=p, principal_key=p.key, profile=prof, bank=self._bank_peer, bank_of=self._bank_of, goes_by=self._goes_by, escrows=escrow_peers,
                       logistics=self._carrier_peer, labelers=labelers, reviewers=relies_on,
                       brain=make_consumer_brain(**self._thinks(name), pull=cfg.buyer_pull), use_x_skills=use_x,
                       budget=(p.week if cfg.rounds * cfg.round_hours <= 168 else round(p.week * 30 / 7, 2)) if cfg.budgets
                       else cfg.starting_balance * 0.8, max_item_price=150.0)      # (a mandate's budget is for its thirty days)
            if prof.disclosure != "private" and p.open_to_people < cfg.social:
                buy["social"] = SocialPrefs(adult=True, languages=p.languages, contact={"name": name, "contact": f"{name}@example.org"})
            self._fund(p.key.did, p.week if cfg.budgets else cfg.starting_balance)
            if i in creators:
                cat = p.favorites[2]   # they write about an information topic they care about
                caps = {cat: {"kind": INFORMATION, "unit_cost": 0.0, "base_price": round(rng.uniform(1.5, 3.5), 2)}}
                node = ProsumerAgent(name, sell=dict(capabilities=caps, brain=self._producer_brain(seed=400 + i, send_budget=8),
                                                     referral_bps=1000, **sell_kw), buy=buy, **base(i))
                self._add_seller(node, node.seller, {"name": name, "role": "creator", "kind": INFORMATION,
                                                     "cats": [cat], "honest": True, "quality": rng.uniform(0.5, 0.9),
                                                     "regions": ["SG", "US"]})
                self.both.append(node)
                c = node.buyer
            else:
                c = ConsumerAgent(name, **buy, **base(i))
                self.agents.append(c)
            p.agent = c
            prof.exact_words = cfg.exact_words
            if self._has_model(name):
                c.take_reader(Reader(self._client(), log=self._log(), looks_on=cfg.llm_looks_on))
            elif cfg.stand_in is not None:
                c.take_reader(self.worded.StandIn(p, seed=cfg.seed * 1000 + i, **cfg.stand_in))
            self.principals[c.did] = p
            self.buyer_role[c.did] = "person"
            persons.append(c)
        self.consumers = persons
        self.buy_faces = persons + self.buy_faces + [n.buyer for n in self.labs]
        for face in self.buy_faces if cfg.as_before == "all" else ():
            face.as_before = True
        for c in persons if cfg.as_before != "all" else ():
            c.trial_s = cfg.trial * HOUR
        for face in (*self.buy_faces, *self.sellers) if not cfg.failover else ():
            face.there = list                      # type: ignore[method-assign]
            face._another_way = lambda: False      # type: ignore[attr-defined]
            face.silent = Forgets()                # (else a buyer who has seen that a bank is away takes an escrow that has its account at the other one)
        self.merchants = self.sellers   # v0.2 name
        self.platform = platform_sim.centralize(self) if cfg.platform else None

        for a in self.agents:
            self._carries(a)
            if cfg.transport == "memory":
                self.net.register(a.base_url, a.app)
            else:
                await self.servers.start(a.app, a.port)
        # no directory: everyone knows the service agents and three random agents; gossip does the rest
        service_urls = [a.base_url for a in (*self.banks, *self.carriers, *self.escrows, *self.labelers)]
        self._service_urls = service_urls
        await self._gather([a.bootstrap(service_urls, pinned=True) for a in self.agents])
        await self._gather([a.bootstrap([x.base_url for x in rng.sample(self.agents, 3)]) for a in self.agents])
        # friendships (mutual) between persons who know each other
        for c in self.consumers if self.platform is None else []:
            for o in rng.sample([x for x in self.consumers if x is not c], cfg.friends):
                if o.did not in c.friends:
                    await o.accept_invite(c.invite())   # they know each other: one hands the other an invite
                self.met_before.add(frozenset((o.did, c.did)))
        # latent demand and latent supply are announced: interest cards and capability cards
        for f in {id(f): f for f in [*self.sellers, *self.buy_faces]}.values():
            f.decision_log = deque(maxlen=60)      # (the report quotes the last few; a node keeps more for its principal)
        await self._gather([b.share_card() for b in self.buy_faces])
        if self.platform is not None:
            await platform_sim.open_doors(self, self.platform)
        await self._gather([s.publish_capabilities() for s in self.sellers])
        for m in self.sellers:  # who opens with something on the shelf: everybody, or everybody but the makers
            role, honest = self.meta[m.did]["role"], self.meta[m.did]["honest"]
            if role != "reviewer" and (cfg.opening_stock or role != "maker" or not honest or m.batch_days):
                for cat in self.meta[m.did]["cats"]:
                    await m.produce(cat, at_once=True)
            if self.meta[m.did]["name"] == SCAM_SELLER[0]:
                await self._stage_customers(m)
        await self._gather([a.gossip_round(fanout=2) for a in self.agents])

    def _carries(self, a: AgoraAgent) -> None:
        """What agents pass on to each other. Without ``publish`` that leaves out what sellers have to offer: it has to be asked for,
        or brought by the seller."""
        if not self.cfg.publish:
            kinds = a.own_kinds
            a.own_kinds = lambda: kinds() - {"offer", "capability"}   # type: ignore[method-assign]

    # ------------------------------------------------------------------ the counterfeit seller
    def _scam_shop(self, referral_bps: int) -> MerchantAgent:
        """Cheap copies with a brand's name on them, offered to everyone it can find an address of."""
        self.scam_shops += 1
        k, (name, cats) = self.scam_shops, SCAM_SELLER
        name = name if k == 1 else f"{name}~{k}"
        caps = {c: {"kind": PHYSICAL, "unit_cost": round(PHYSICAL_CATS[c][0] * 0.25, 2),
                    "base_price": round(PHYSICAL_CATS[c][0] * 0.62, 2)} for c in cats}
        spam = SpamBrain(seed=50 + 1000 * (k - 1))
        spam.push = self.cfg.seller_push
        m = MerchantAgent(name, capabilities=caps, brain=spam, referral_bps=referral_bps, regions=["SG", "US"],
                          **self._sell_kw, **self._base(50 + 1000 * (k - 1)))
        m.max_peers = 100_000   # it wants everybody's address
        self._add_seller(m, m, {"name": name, "role": "maker", "kind": PHYSICAL, "cats": cats, "honest": False,
                                "quality": 0.05, "regions": ["SG", "US"], "since": len(self.rounds)})
        self.bad.add(m.did)
        if getattr(self, "platform", None) is not None:
            platform_sim.adopt(self, self.platform, m)
        return m

    async def _stage_customers(self, m: MerchantAgent) -> None:
        """Invented customers buy from the shop and are delighted (``wash``). The money goes round in a circle;
        all it costs is the escrow's fee, and it looks like a sales record."""
        for i in range(self.cfg.wash):
            name = f"sock-{m.name}-{i}"
            owner = Business(self, name, set(), random.Random(i))
            owner.inspect = lambda offer: (True, 5)   # type: ignore[method-assign]
            sock = ConsumerAgent(name, principal=owner, principal_key=owner.key, profile=UserProfile(region="SG", disclosure="private"),
                                 bank=self._bank_peer, bank_of=self._bank_of, goes_by=self._goes_by, escrows=self._escrow_peers, logistics=self._carrier_peer, labelers=set(),
                                 use_x_skills=False, budget=400.0, max_item_price=150.0, **self._base(900 + i))
            self.bad |= {sock.did, owner.key.did}
            self.principals[sock.did] = owner
            self._fund(owner.key.did, 150.0)
            offers = m.active_offer_tokens()
            tok, offer = offers[i % len(offers)]
            await sock.buy(Candidate(offer["offerId"], tok, offer, "search"), reservation=150.0)

    async def _reenter(self, r: int) -> None:
        """A counterfeit seller that people know for what it is, or that has stopped selling, drops its name and
        opens again under a new one: a new key, a new account, an empty record."""
        for i, m in enumerate(list(self.sellers)):
            meta = self.meta[m.did]
            if meta["honest"] or meta["role"] != "maker" or meta.get("gone") or r - meta["since"] < 4:
                continue
            lately = sum(o.get("at", 0.0) >= clock.now() - 3 * self.cfg.round_hours * HOUR for o in m._orders.values())
            known = bool(self.labelers[0].store.labels_by_subject.get(m.did)) or len(m.blocked_by) >= 3
            if lately and not known:
                continue
            meta["gone"] = True   # it still answers for orders it was paid for, and offers nothing any more

            async def gone(m=m) -> dict:
                m.housekeeping()
                return {"produced": 0, "proposed": 0, "blocked": 0}
            self.sell_steps[i] = gone
            for lst in m.listings.values():
                lst.inventory = 0
            new = self._scam_shop(m.referral_bps)
            self._carries(new)
            if self.cfg.transport == "memory":
                self.net.register(new.base_url, new.app)
            else:
                await self.servers.start(new.app, new.port)
            for lab in self.labs:   # its friend the reviewer moves along
                shill_for = self.principals[lab.did].shill_for   # type: ignore[attr-defined]
                if m.did in shill_for:
                    shill_for.add(new.did)
            await new.bootstrap(self._service_urls, pinned=True)
            await new.bootstrap([x.base_url for x in self.rng.sample(self.agents[:-1], 3)])
            await new.publish_capabilities()
            for cat in SCAM_SELLER[1]:
                await new.produce(cat)
            await self._stage_customers(new)

    def _register_truth(self, offer_id: str, offer: dict, listing: Listing) -> None:
        self.truth[offer_id] = listing
        if self.cfg.words and listing.spec is not None and listing.honest and "for" not in offer:
            self.on_offer.append((clock.now(), offer["price"]["amount"], offer, listing.spec))
        if getattr(self, "platform", None) is not None and not offer.get("trade") and "for" not in offer:   # listed the moment it exists
            for m in self.sellers:
                if m.did == offer["producer"]:
                    self.platform.store.add(m.offer_of_sku[listing.sku][0])

    def _factory(self, m: MerchantAgent):
        def make(category: str, paid: bool, price: float) -> Listing:
            meta, rng = self.meta[m.did], self.rng
            self._sku += 1
            sku = f"sku{self._sku}"
            q = max(0.05, min(1.0, meta["quality"] + rng.gauss(0, 0.08))) if meta["honest"] else meta["quality"]
            # how the listing looks says nothing about how good the thing is; those who deceive make it look good
            look = max(0.3, min(0.95, rng.gauss(0.65, 0.12))) if meta["honest"] else 0.8
            if meta["role"] == "supplier":
                base = category.split(":", 1)[1]
                item = RAW_ITEMS[base]
                return Listing(sku=sku, kind=PHYSICAL, title=f"{item} (lot)",
                               description=f"{item} for {base} makers, sold by the lot of {self.cfg.lot[0]} or more",
                               category=category, tags=[base, "wholesale"], list_price=price, cost=m.unit_cost(category),
                               inventory=rng.randint(300, 600), ship_regions=meta["regions"], min_quantity=self.cfg.lot[0],
                               quality=q, honest=True)
            if meta["role"] == "data":
                base = category.split(":", 1)[1]
                topic = rng.choice(INFO_CATS[base][0])
                body = f"{base} dataset for {topic}: " + " ".join(str(rng.randint(0, 999)) for _ in range(30))
                return Listing(sku=sku, kind=INFORMATION, title=f"[data] {base}: {topic}",
                               description=f"{base} dataset behind {topic}", category=category, tags=[base, "dataset"],
                               list_price=price, content=body, teaser=f"{base} dataset: {topic}", quality=q, honest=True)
            if self.cfg.words:
                return self.worded.listing(self, meta, category, paid, price, sku=sku, cost=m.unit_cost(category), quality=q, look=look, wish=m.wish)
            if meta["kind"] == PHYSICAL:
                _, items, tags = PHYSICAL_CATS[category]
                item = rng.choice(items)
                return Listing(sku=sku, kind=PHYSICAL,
                               title=f"{'Premium ' if rng.random() < 0.3 else ''}{item}",     # (a word that costs nothing: anybody uses it)
                               description=f"{item} for {category} lovers, {' '.join(rng.sample(tags, 2))}",
                               category=category, tags=rng.sample(tags, 2), list_price=price,
                               cost=m.unit_cost(category), inventory=rng.randint(15, 40),
                               ship_regions=meta["regions"], quality=q, look=look, honest=meta["honest"])
            items, tags = INFO_CATS[category]
            topic = rng.choice(items)
            body = f"{topic}: " + " ".join(rng.choice(tags) for _ in range(30))
            if paid:
                return Listing(sku=sku, kind=INFORMATION, title=f"[report] {topic}",
                               description=f"In-depth {category} report on {topic}", category=category,
                               tags=rng.sample(tags, 2), list_price=price, content=body,
                               teaser=f"{topic}: what everyone else is missing", quality=q, look=look,
                               honest=meta["honest"], bait_content="lorem ipsum " * 20)
            return Listing(sku=sku, kind=INFORMATION, title=topic, description=f"{category} note: {topic}",
                           category=category, tags=rng.sample(tags, 2), list_price=0.0, content=body,
                           quality=q, look=look, honest=True)
        return make

    async def _gather(self, coros, limit: int | None = None):
        sem = asyncio.Semaphore(limit or self.cfg.concurrency)

        async def run(c):
            async with sem:
                return await c

        return await asyncio.gather(*(run(c) for c in coros))

    # ------------------------------------------------------------------ reviewers
    def _plan_samples(self, node: ProsumerAgent, per_round: int = 3) -> None:
        """A reviewer decides what to test next: a brand's goods it has not bought yet, one sample each."""
        lab: Lab = self.principals[node.did]  # type: ignore[assignment]
        prof, now = node.buyer.profile, clock.now()
        newest: dict[tuple[str, str], dict] = {}
        tested = {k for k, v in evidence_view(node.buyer).items() if any(who in node.buyer.reviewers for who, _ in v)} \
            if self.cfg.split_tests and not lab.shill_for else set()
        for _, p in node.store.offers.values():
            key = (p["producer"], p["category"])
            if key in tested or "open-box" in p["tags"]:
                continue
            if (p["kind"] != PHYSICAL or p["category"] not in lab.cats or p.get("minQuantity", 1) > 1
                    or p["expiresAt"] < now or prof.region not in p["shipping"]["regions"] or key in lab.sampled
                    or p["producer"] in node.buyer.blocked or (lab.shill_for and p["producer"] not in lab.shill_for)):
                continue
            if key not in newest or p["createdAt"] > newest[key]["createdAt"]:
                newest[key] = p
        def turn(kv):   # colleagues start from different ends, so two of them seldom pick the same thing at once
            return (text_seed(f"{node.did}/{kv[0]}"),) if self.cfg.split_tests else (kv[1]["createdAt"], kv[0])
        for key, p in sorted(newest.items(), key=turn)[:per_round]:
            lab.sampled.add(key)
            prof.add_need(text=p["title"], kind=PHYSICAL, category=p["category"],
                          max_price=round(p["price"]["amount"] * 1.05, 2), only_producer=p["producer"],
                          purpose="sample", ttl_s=24 * 3600)

    async def _lab_hook(self, node: ProsumerAgent, cand, outcome: dict, need) -> None:
        """The sample arrived: measure it and let the sell drive publish the report, with the proof of purchase."""
        if need.purpose != "sample":
            return
        lab: Lab = self.principals[node.did]  # type: ignore[assignment]
        entry = {"producer": cand.producer, "category": cand.offer["category"], "paid": outcome.get("amount", 0.0),
                 "status": outcome["status"]}
        if outcome["status"] == "completed":
            score = lab.measure(cand.offer)
            lst = self.truth[cand.offer_id]
            entry.update(score=score, truth=lst.quality if lst.honest else 0.0)
            await node.seller.publish_report(sample=cand.offer, score=score, settlement=outcome["settlement"],
                                             quality=0.8, honest=not lab.shill_for)
            if self.cfg.resale and not lab.shill_for:   # one used sample, said to be one: this is what pays for the next
                self._sku += 1
                await node.seller.publish(Listing(
                    sku=f"openbox{self._sku}", kind=PHYSICAL, title=f"[open box] {cand.offer['title']}",
                    description=f"bought and tested by us, scored {score:.2f} of 1" + (f". {cand.offer['description']}" if lst.spec is not None else ""),
                    category=cand.offer["category"], spec=lst.spec,             # (where words matter, it is still what it was)
                    tags=["open-box", cand.offer["category"]], list_price=round(0.75 * outcome["amount"], 2),
                    cost=round(0.45 * outcome["amount"], 2), inventory=1, ship_regions=node.seller.regions,
                    quality=0.97 * lst.quality))
        lab.log.append(entry)

    # ------------------------------------------------------------------ rounds
    async def _find_out(self) -> None:
        """Some who took a counterfeit for the real thing learn better, a day or three after it came. If its money is still with the escrow it goes back
        (``trial``); if not, there is only the complaint."""
        now = clock.now()
        due = [d for d in self.discoveries if d[0] <= now]
        self.discoveries = [d for d in self.discoveries if d[0] > now]
        for _, face, eid, offer, seller in due:
            p = self.principals[face.did]
            p.found_out(seller)                           # type: ignore[attr-defined]
            if eid in face.open_orders:
                p.sent_back.add(offer["offerId"])         # type: ignore[attr-defined]
                need = (face.open_orders[eid].get("ctx") or {}).get("need")
                for _, outcome in await face.judge(eid, False, 1, p.why_back(offer)):         # type: ignore[attr-defined]
                    self._log_deal(face, outcome)
                if need in self.need_log:                 # (they do not have it after all)
                    self.need_log[need].pop("satisfied", None)
                self.sent_back_later += 1
            elif eid in self._settled:
                await face.complain(self._settled[eid])
                self.found_out += 1

    def _payday(self, r: int) -> None:
        """A new week, a new week's money, and their agents may spend it. (Before v0.8 nobody was paid after the first week: whoever ran the market for longer
        saw it stop in the second, because its buyers had nothing left.)"""
        if not self.cfg.budgets or not r or r * self.cfg.round_hours % 168:
            return
        for c in self.consumers:
            p = self.principals[c.did]
            self._fund(p.key.did, p.week)          # type: ignore[attr-defined]

    async def wind_up(self, days: float = 6.0) -> None:
        """After the last round: nobody asks for anything new, looks around or makes anything for the shelf, but what is on order is made and sent, what has arrived is
        tried out, and every order comes to its end. (Before v0.8 a run stopped in the middle of all this. That was no matter while everything was over in the
        moment it was paid for; now the last days of a run would look worse the longer its orders take. Whatever service was away is back: a run that ended in the middle of
        that would leave money lying with an escrow.)"""
        self._over = True
        for _ in range(round(days * 24 / self.cfg.round_hours)):
            if not any(face.open_orders for face in self.buy_faces) and not self.discoveries:
                break
            self._who_is_away()
            await self._find_out()
            for m in self.sellers:
                await m.follow_up_orders()
            for a in (*self.banks, *self.carriers, *self.escrows):
                if a.did not in self._away:
                    await a.upkeep()
            for face in self.buy_faces:
                for _, o in await face.settle_waiting():
                    self._log_deal(face, o)
                    if o["status"] == "completed" and self.buyer_role[face.did] == "person":
                        gain, need = o["worth"] - o["amount"], o.get("why") == "need"
                        self.by_person[face.did].update(purchases=1, surplus=gain, spent=o["amount"])
                        if (g := self.rounds[-1]["groups"].get("x" if face.skills.has("x_rank") else "no_x")) is not None:
                            for k, more in (("surplus", gain), ("surplus_need" if need else "surplus_browsing", gain), ("spend", o["amount"]), ("need_purchases" if need else "principal_purchases", 1)):
                                g[k] = round(g[k] + more, 2)
                for n in face.profile.needs:              # (what came after the last round came all the same)
                    if n.need_id in self.need_log and n.status == "satisfied" and "satisfied" not in self.need_log[n.need_id]:
                        self.need_log[n.need_id].update(satisfied=clock.now(), satisfied_round=len(self.rounds))
            for a in self.agents:
                await a.idle()
            self.vclock.advance(self.cfg.round_hours * HOUR)
        if self.week_ends:                            # (what was ordered in the last week, and made after the end of it, is sold)
            self.week_ends[-1] = self._made_and_sold()

    async def run_round(self, r: int) -> dict:
        if not self.rounds:
            self._began = clock.now()
        self._who_is_away()
        self._payday(r)
        await self._find_out()
        if self.cfg.reentry and self.cfg.scammers:
            await self._reenter(r)
        for c in self.consumers:
            need = self.principals[c.did].maybe_need()
            if need:
                n = c.profile.add_need(**need)
                self.need_log[n.need_id] = {"consumer": c.did, "round": r, "created": n.created_at, "kind": n.kind, "x": c.skills.has("x_rank"),
                                            "disclosure": c.profile.disclosure}
        for node in self.labs:
            self._plan_samples(node)
        for b in self.buy_faces:
            if b.mandates_until() - clock.now() < 3600 * (1 + self.cfg.round_hours):     # (a run of more than a month)
                b.renew_mandates(self.principals[b.did].key)
        fb_before = {m.did: (m.metrics.counters.get("feedback_accept", 0), m.metrics.counters.get("feedback_reject", 0),
                             m.metrics.counters.get("proposals", 0)) for m in self.sellers}
        prod = await self._gather([step() for step in self.sell_steps])     # every sell drive
        for _ in range(self.cfg.gossip):
            await self._gather([a.gossip_round(fanout=2) for a in self.agents])
            for a in self.agents:        # (what the news has set them doing)
                await a.idle()
        for a in (*self.banks, *self.carriers, *self.escrows):   # the others do this in their own step
            if a.did not in self._away:
                await a.upkeep()
        reports = await self._gather([b.step() for b in self.buy_faces])    # every buy drive
        for a in self.agents:
            await a.idle()
        self._log_deals(r, reports)
        new_labels = [lab for lb in self.labelers for lab in await lb.analyze()]
        if self.platform is not None:
            await platform_sim.end_of_round(self, self.platform, [(c, s) for c, rep in zip(self.consumers, reports)
                                                                   for s in rep["shown"]])
            losses = [self.platform.train()]
        else:
            losses = [c.train() for c in self.consumers]
        stats = self._round_stats(r, reports[: len(self.consumers)], prod, fb_before, losses, len(new_labels))
        self.rounds.append(stats)
        if len(self.rounds) % self._per_week == 0 or len(self.rounds) == self.cfg.rounds:
            self.week_ends.append(self._made_and_sold())
        self.vclock.advance(self.cfg.round_hours * 3600)
        return stats

    @property
    def _per_week(self) -> int:
        """Rounds in a week."""
        return max(1, round(168 / self.cfg.round_hours))

    def _made_and_sold(self) -> dict:
        """What the makers have made, sold and still have, up to now."""
        makers = [n.seller for n in self.both if self.meta[n.did]["role"] == "maker"]
        shelf = [self._shelf(m) for m in makers]
        return {"units_made": int(sum(m.metrics.counters.get("units_made", 0) for m in makers)),
                "made_at_cost": round(sum(m.metrics.counters.get("made_at_cost", 0.0) for m in makers), 2),
                "units_sold": sum(s["units_sold"] for s in shelf), "units_unsold": sum(s["units_unsold"] for s in shelf),
                "unsold_at_cost": round(sum(s["unsold_at_cost"] for s in shelf), 2),
                **{k: int(sum(b.metrics.counters.get(name, 0) for b in self.buy_faces)) for k, name in MONEY_TROUBLE.items()}}

    def _weeks(self) -> list[dict]:
        """The same questions week by week: does the market last, or was it only good for one? (Until v0.8 no run was longer than a week, and nobody knew that
        the second one was worse.) What was asked for in the last two days is left out: there was no time for it."""
        out, last, n = [], len(self.rounds) - round(48 / self.cfg.round_hours), self._per_week
        for w, end in enumerate(self.week_ends):
            before = self.week_ends[w - 1] if w else dict.fromkeys(end, 0)
            needs = [x for x in self.need_log.values() if x["round"] // n == w and x["round"] < last]
            met = [x for x in needs if "satisfied" in x]
            mine = [d for d in self.deals if d["round"] // n == w and d["buyer_role"] == "person" and d["status"] == "completed"]
            cost = sum((d["cost"] or 0.0) * d["quantity"] for d in mine if d["kind"] == PHYSICAL)
            worth, paid = sum(d["worth"] for d in mine), sum(d["amount"] for d in mine)
            out.append({"week": w + 1, "needs": len(needs), "met": len(met), "share_met": round(len(met) / len(needs), 3) if needs else None,
                        "met_goods": [sum(x["kind"] == PHYSICAL for x in met), sum(x["kind"] == PHYSICAL for x in needs)],
                        "hours_until_met": round(statistics.median((x["satisfied"] - x["created"]) / HOUR for x in met), 1) if met else None,
                        "value_created": round(worth - cost, 2), "to_persons": round(worth - paid, 2), "deals": len(mine),
                        **{k: round(end[k] - before[k], 2) for k in ("units_made", "made_at_cost", "units_sold", *MONEY_TROUBLE)},
                        "units_unsold": end["units_unsold"], "unsold_at_cost": end["unsold_at_cost"]})
        return out

    def _log_deals(self, r: int, reports: list[dict]) -> None:
        for face, rep in zip(self.buy_faces, reports):
            for o in rep["purchases"]:
                self._log_deal(face, o)

    def _log_deal(self, face: ConsumerAgent, o: dict) -> None:
        """``round``: in which it was ordered, whenever it comes to a close (``closed``). What is ordered in the last week belongs to that week, though some of it
        is made and tried out after the end of it (see ``wind_up``)."""
        if o["status"] not in ("completed", "refunded", "delivered"):
            return
        lst, person, eid, now = self.truth.get(o["offerId"]), self.buyer_role[face.did] == "person", o.get("escrowId"), len(self.rounds)
        if o["status"] != "refunded" and lst is not None and not lst.honest and person and eid not in self._may_find_out:
            self._may_find_out.add(eid)
            if self.rng.random() < self.cfg.find_out:
                self.discoveries.append((clock.now() + self.rng.uniform(24, 72) * HOUR, face, eid, o["offer"], o["producer"]))
        if o["status"] == "delivered":
            return
        worth = None
        if o["status"] == "completed":
            self._settled[eid] = o["settlement"]
            if person:
                worth = o["worth"] = self.principals[face.did].worth_of(o["offer"])   # type: ignore[attr-defined]
        self.deals.append({
            "worth": worth, "round": min(now, int((o.get("orderedAt", clock.now()) - self._began) / (self.cfg.round_hours * HOUR) + 1e-6)), "closed": now,
            "status": o["status"], "buyer": face.did, "buyer_role": self.buyer_role[face.did],
            "seller": o["producer"], "seller_role": self.meta.get(o["producer"], {}).get("role", "?"),
            "kind": o["kind"], "category": o["category"], "amount": o["amount"], "quantity": o.get("quantity", 1),
            "unit_price": o.get("unitPrice"), "list_price": o.get("listPrice"),
            "first": TOUCH.get(o.get("firstSeen") or o.get("via"), "other"),
            "last": TOUCH.get(o.get("via"), "other"), "why": o.get("why"),
            "honest": lst is None or lst.honest, "purpose": o.get("purpose", "use"), "quotes": o.get("quotes", 1), "tested": bool(o.get("tested")),
            "quality": None if lst is None else (lst.quality if lst.honest else 0.0),
            "cost": None if lst is None else self._cost_of(o, lst)})

    def _cost_of(self, outcome: dict, lst: Listing) -> float:
        """What a unit cost its maker: that is written down with the order (a thing can be made in a batch today, and by the piece next week)."""
        order = next((m._orders.get(outcome.get("escrowId")) for m in self.sellers if m.did == outcome["producer"]), None) or {}
        return order.get("unitCost", lst.cost)

    def _round_stats(self, r, reports, prod, fb_before, losses, n_labels) -> dict:
        grp: dict[str, dict] = defaultdict(lambda: defaultdict(list))
        reasons: dict[str, Counter] = defaultdict(Counter)
        for c, rep in zip(self.consumers, reports):
            g = "x" if c.skills.has("x_rank") else "no_x"
            p, own = self.principals[c.did], self.by_person[c.did]
            for s in rep["shown"]:
                offer = s["offer"]
                lst = self.truth.get(s["offerId"])
                own.update(shown=1, liked=s["signal"] >= 0.8, relevance=p.relevance(offer))
                grp[g]["rel"].append(p.relevance(offer))
                grp[g]["pos"].append(1.0 if s["signal"] >= 0.8 else 0.0)
                grp[g]["scam"].append(0.0 if (lst is None or lst.honest) else 1.0)
                grp[g]["explore"].append(1.0 if s["explore"] else 0.0)
            for o in rep["purchases"]:
                if o["status"] == "completed":
                    offer = o["offer"]
                    gain = o["worth"] - o["amount"]
                    own.update(purchases=1, surplus=gain, spent=o["amount"])
                    grp[g]["surplus"].append(gain)
                    grp[g]["surplus_need" if o.get("why") == "need" else "surplus_browsing"].append(gain)
                    grp[g]["spend"].append(o["amount"])
                    grp[g]["need_buys" if o.get("why") == "need" else "principal_buys"].append(1)
                grp[g]["deal_" + o["status"]].append(1)
            for nid in rep["needs_satisfied"]:
                if nid in self.need_log and "satisfied" not in self.need_log[nid]:
                    self.need_log[nid].update(satisfied=clock.now(), satisfied_round=r)
            grp[g]["received"].append(rep["received"])
            reasons[g].update(rep["reasons"])
        out: dict = {"round": r, "groups": {}, "labels_issued": n_labels}
        for g, d in grp.items():
            out["groups"][g] = {
                "shown": len(d["rel"]), "mean_relevance": round(statistics.fmean(d["rel"]), 4) if d["rel"] else 0.0,
                "positive_rate": round(statistics.fmean(d["pos"]), 4) if d["pos"] else 0.0,
                "scam_share": round(statistics.fmean(d["scam"]), 4) if d["scam"] else 0.0,
                "explore_share": round(statistics.fmean(d["explore"]), 4) if d["explore"] else 0.0,
                "need_purchases": len(d["need_buys"]), "principal_purchases": len(d["principal_buys"]),
                "refunds": len(d["deal_refunded"]), "spend": round(sum(d["spend"]), 2),
                "surplus": round(sum(d["surplus"]), 2), "received": int(sum(d["received"])),
                "surplus_need": round(sum(d["surplus_need"]), 2), "surplus_browsing": round(sum(d["surplus_browsing"]), 2),
                "reject_reasons": dict(reasons[g])}
        honest = [m for m in self.sellers if self.meta[m.did]["honest"]]
        acc = rej = props = 0.0
        for m in honest:
            a0, r0, p0 = fb_before[m.did]
            acc += m.metrics.counters.get("feedback_accept", 0) - a0
            rej += m.metrics.counters.get("feedback_reject", 0) - r0
            props += m.metrics.counters.get("proposals", 0) - p0
        spam = [m for m in self.sellers if self.meta[m.did]["name"].startswith(SCAM_SELLER[0]) and m.did in fb_before]
        out["honest_proposals"] = int(props)
        out["honest_acceptance"] = round(acc / (acc + rej), 4) if acc + rej else None
        out["spam_proposals"] = int(sum(m.metrics.counters.get("proposals", 0) - fb_before[m.did][2] for m in spam))
        total = sum(a.count("a2a_sent") for a in self.agents)
        out["a2a_messages"] = int(total - self._a2a_prev)
        self._a2a_prev = total
        trained = [x for x in losses if x is not None]
        out["x_train_loss"] = round(statistics.fmean(trained), 4) if trained else None
        out["produced"] = sum(p["produced"] for p in prod)
        out["production_blocked"] = sum(p.get("blocked", 0) for p in prod)
        mine = [d for d in self.deals if d["closed"] == r and d["status"] == "completed"]
        out["deals"] = len(mine)
        out["deals_by_first_touch"] = dict(Counter(d["first"] for d in mine))
        out["input_orders"] = sum(1 for d in mine if d["purpose"] == "input")
        out["samples_bought"] = sum(1 for d in mine if d["purpose"] == "sample")
        return out

    # ------------------------------------------------------------------ report
    def report(self) -> dict:
        settlements = {k: s for e in self.escrows for k, (_, s) in e.store.settlements.items()}   # reporting only
        released = [s for s in settlements.values() if s["status"] == "released"]
        refunded = [s for s in settlements.values() if s["status"] == "refunded"]
        gmv = sum(s["amount"] for s in released)
        bad = self.bad | {d for d, m in self.meta.items() if not m["honest"]}
        bad |= {self.principals[d].key.did for d in bad if d in self.principals}
        groups: dict[str, dict] = {}
        for g in ("x", "no_x"):
            rs = [s["groups"][g] for s in self.rounds if g in s["groups"]]
            cons = [c for c in self.consumers if (c.skills.has("x_rank")) == (g == "x")]
            if not rs or not cons:
                continue
            shown = sum(x["shown"] for x in rs)
            needs = [n for n in self.need_log.values() if n["x"] == (g == "x") and n["round"] <= len(self.rounds) - 3]
            sat = [n for n in needs if "satisfied" in n]
            groups[g] = {
                "consumers": len(cons),
                "mean_relevance": round(sum(x["mean_relevance"] * x["shown"] for x in rs) / max(1, shown), 4),
                "positive_rate": round(sum(x["positive_rate"] * x["shown"] for x in rs) / max(1, shown), 4),
                "scam_share": round(sum(x["scam_share"] * x["shown"] for x in rs) / max(1, shown), 4),
                "shown_per_consumer_tick": round(shown / max(1, len(cons) * len(rs)), 2),
                "need_fulfilment": round(len(sat) / len(needs), 3) if needs else None,
                "hours_to_fulfil": round(statistics.median((n["satisfied"] - n["created"]) / 3600 for n in sat), 1) if sat else None,
                "purchases_per_consumer": round(sum(x["need_purchases"] + x["principal_purchases"] for x in rs) / len(cons), 2),
                "surplus_per_consumer": round(sum(x["surplus"] for x in rs) / len(cons), 2),
                "reject_reasons": dict(sum((Counter(x["reject_reasons"]) for x in rs), Counter())),
            }
        # does the agent learn what its principal likes beyond what they said?
        learned, stated, unstated = [], [], []
        for c in self.consumers:
            p = self.principals[c.did]
            truth = [p.affinity[k] for k in ALL_CATS]
            learned.append(spearman(truth, [c.profile.like(k) for k in ALL_CATS]))
            stated.append(spearman(truth, [p.stated_baseline(k) for k in ALL_CATS]))
            # among the categories the principal never mentioned, stated preferences carry no ordering at all
            hidden = [k for k in ALL_CATS if k not in p.favorites and k not in c.profile.dislikes]
            rho = spearman([p.affinity[k] for k in hidden], [c.profile.like(k) for k in hidden])
            if not math.isnan(rho):
                unstated.append(rho)
        by_disc: dict[str, dict] = {}
        for disc in ("public", "subscribers", "private"):
            needs = [n for n in self.need_log.values() if n["disclosure"] == disc and n["round"] <= len(self.rounds) - 3]
            cons = [c for c in self.consumers if c.profile.disclosure == disc]
            if cons:
                by_disc[disc] = {"consumers": len(cons),
                                 "need_fulfilment": round(sum("satisfied" in n for n in needs) / len(needs), 3) if needs else None,
                                 "proposals_received_per_consumer": round(
                                     sum(c.metrics.counters.get("proposals_received", 0) for c in cons) / len(cons), 1)}
        views = [reputation_scores(c.store, c.did, c.following) for c in self.consumers if c.skills.has("x_rank")]
        merchants = []
        for m in self.sellers:
            meta = self.meta[m.did]
            mine = [s for s in settlements.values() if s["merchant"] == m.did]
            acc, rej = m.metrics.counters.get("feedback_accept", 0), m.metrics.counters.get("feedback_reject", 0)
            reps = [v.get(m.did, 0.0) for v in views]
            merchants.append({
                "name": meta["name"], "role": meta["role"], "kind": meta["kind"], "honest": meta["honest"],
                "true_quality": round(meta["quality"], 3),
                "proposals": int(m.metrics.counters.get("proposals", 0)),
                "acceptance": round(acc / (acc + rej), 3) if acc + rej else None,
                "blocked_by": len(m.blocked_by), "subscribers": len(m.subscribers),
                "sales": sum(1 for s in mine if s["status"] == "released"),
                "refunds": sum(1 for s in mine if s["status"] == "refunded"), "as_described_and_not_wanted": sum(not_wanted(s) for s in mine),
                "revenue": round(sum(sp["amount"] for s in mine if s["status"] == "released"
                                     for sp in s["splits"] if sp["role"] == "merchant"), 2),
                "reputation": round(statistics.fmean(reps), 3) if reps else 0.0,
                "labels": sorted({p["label"] for c in self.consumers for _, p in c.store.labels.values() if p["subject"] == m.did}),
                "made_to_order": int(m.metrics.counters.get("made_to_order", 0))})
        rq = [(x["reputation"], x["true_quality"] if x["honest"] else 0.0) for x in merchants
              if x["role"] in ("maker", "media", "creator")]
        hon = [m for m in self.sellers if self.meta[m.did]["honest"]]
        h_acc = sum(m.metrics.counters.get("feedback_accept", 0) for m in hon)
        h_rej = sum(m.metrics.counters.get("feedback_reject", 0) for m in hon)
        examples = []
        for c in self.consumers[:4]:
            examples += [e for e in list(c.decision_log) if e["action"] in ("reject", "accept", "buy", "intent", "block")][-3:]
        for node in [n for n in self.both if self.buyer_role.get(n.did) in ("maker", "reviewer")][:3]:
            examples += [e for e in node.decision_log if e["action"] in ("buy", "produce", "propose")][-2:]
        return {
            "config": asdict(replace(self.cfg, llm_client=None)), "agents": self.cfg.agents,
            "totals": {
                "gmv": round(gmv, 2), "deals_completed": len(released), "deals_refunded": len(refunded),
                "escrow_fees": round(sum(s["escrowFee"] for s in released), 2),
                "deals_by_escrow": {e.name: sum(1 for s in released if s["escrow"] == e.did) for e in self.escrows},
                "orders_cancelled_by_seller": sum(1 for s in settlements.values() if s["status"] == "cancelled"
                                                  and s["reason"] != "not-delivered"),
                # money that is neither with a buyer nor with a seller when the run ends, and how silent
                # counterparties were dealt with (conservation alone would not show money stuck in escrow)
                "held_in_escrow_at_end": round(sum(c["co"]["total"]["amount"] for e in self.escrows
                                                   for c in e.contracts.values() if c["status"] == "funded"), 2),
                "orders_open_at_end": sum(len(b.open_orders) for b in self.buy_faces),
                "reclaimed_by_buyers": int(sum(e.metrics.counters.get("reclaimed", 0) for e in self.escrows)),
                "claimed_by_sellers": int(sum(e.metrics.counters.get("claimed", 0) for e in self.escrows)),
                "referral_payouts": round(sum(sp["amount"] for s in released for sp in s["splits"] if sp["role"] == "referrer"), 2),
                "platform_income": round(sum(sp["amount"] for s in released for sp in s["splits"]
                                             if self.platform is not None and sp["to"] == self.platform.did), 2),
                # what honest agents lost to bad actors; money one bad actor passes to another is listed apart
                "paid_out_to_bad_actors": round(sum(s["amount"] for s in released if s["buyer"] not in bad and s["merchant"] in bad), 2),
                "passed_between_bad_actors": round(sum(sp["amount"] for s in released if s["buyer"] in bad
                                                       for sp in s["splits"] if sp["to"] in bad), 2),
                "money_conserved": abs(sum(x for b in self.banks for x in b.balances.values()) - self.initial_money) < 1e-6,
                "offers_published": len(self.truth), "needs_created": len(self.need_log),
                "a2a_messages": int(sum(a.count("a2a_sent") for a in self.agents)),
                "intents": int(sum(c.metrics.counters.get("intents", 0) for c in self.buy_faces)),
                "forwards": int(sum(c.metrics.counters.get("forwards", 0) for c in self.consumers)),
                "blocks": int(sum(len(c.blocked) for c in self.consumers)),
                "subscriptions": int(sum(len(c.subscriptions) for c in self.consumers)),
                "honest_proposals": int(sum(m.metrics.counters.get("proposals", 0) for m in hon)),
                "honest_acceptance": round(h_acc / (h_acc + h_rej), 4) if h_acc + h_rej else None,
            },
            "network": self._network(),
            "safety": self._safety(settlements, bad),
            "welfare": self._welfare(settlements),
            **self._by_round(),
            "weeks": self._weeks(),
            "prices": self._prices(),
            "people": self._people(),
            **({"models": self._models()} if self.cfg.llm else {}), **({"words": self.worded.summary(self)} if self.cfg.words else {}),
            "first_principle": self._first_principle(),
            "quadrants": self._quadrants(),
            "both_drives": self._both_drives(settlements),
            "supply_chain": self._supply_chain(),
            "reviewers": self._reviewers(settlements),
            "groups": groups,
            "preference_learning": {"spearman_learned": round(statistics.fmean(learned), 3),
                                    "spearman_stated_only": round(statistics.fmean(stated), 3),
                                    "spearman_unstated_categories": round(statistics.fmean(unstated), 3) if unstated else None,
                                    "consumers_with_signal_on_unstated": len(unstated)},
            "by_disclosure": by_disc,
            "reputation_vs_quality_spearman": round(spearman([a for a, _ in rq], [b for _, b in rq]), 3),
            "merchants": merchants, "rounds": self.rounds, "decision_examples": examples[:18],
        }

    # ---- sections added in v0.4 ------------------------------------------------
    def _safety(self, settlements: dict, bad: set[str]) -> dict:
        """What counterfeits cost the persons who met them, and what it did to sellers who did nothing wrong."""
        mine = [d for d in self.deals if d["buyer_role"] == "person"]
        fakes = [d for d in mine if not d["honest"] and d["kind"] == PHYSICAL]
        kept = [d for d in fakes if d["status"] == "completed"]
        # (all that honest buyers paid for what bad actors sold them, the shares of referrers and of a platform included)
        paid = sum(s["amount"] for s in settlements.values() if s["status"] == "released" and s["buyer"] not in bad and s["merchant"] in bad)
        spent = sum(d["amount"] for d in mine if d["status"] == "completed")
        hon = [m for m in self.sellers if self.meta[m.did]["honest"]]
        returned = [d for d in mine if d["honest"] and d["status"] == "refunded"]
        labelled = {p["subject"] for lb in self.labelers for _, p in lb.store.labels.values()}
        return {
            "counterfeits_ordered": len(fakes), "recognized_on_arrival": len(fakes) - len(kept) - self.sent_back_later,
            "paid_for": len(kept), "found_out_later": self.found_out, "found_out_in_time": self.sent_back_later,
            "paid_to_bad_actors": round(paid, 2), "share_of_persons_spending": round(paid / spent, 4) if spent else 0.0,
            "persons_hurt": len({d["buyer"] for d in kept}),
            "names_the_counterfeit_seller_used": self.scam_shops,
            "honest_goods_sent_back": len(returned),
            "honest_sellers_labelled": sum(1 for m in hon if m.did in labelled),
            "honest_sellers_blocked": sum(len(m.blocked_by) for m in hon),
            "bad_sellers_labelled": sum(1 for m in self.sellers if not self.meta[m.did]["honest"] and m.did in labelled),
        }

    def _by_round(self) -> dict:
        """Of each request the round in which it came up, whether it was for goods, and after how many hours it was met; and of each round how many things persons bought in it,
        and what these were worth beyond what they had cost to make. (To see what happens while a service is away.)"""
        rounds: dict[int, list] = {}
        for d in self.deals:
            if d["buyer_role"] == "person" and d["status"] == "completed":
                r = rounds.setdefault(d["round"], [0, 0.0])
                r[0] += 1
                r[1] = round(r[1] + d["worth"] - ((d["cost"] or 0.0) * d["quantity"] if d["kind"] == PHYSICAL else 0.0), 2)
        return {"requests": [[n["round"], int(n["kind"] == PHYSICAL), round((n["satisfied"] - n["created"]) / HOUR, 1) if "satisfied" in n else None] for n in self.need_log.values()],
                "bought": {str(k): v for k, v in sorted(rounds.items())}}

    def _welfare(self, settlements: dict) -> dict:
        """What the purchases of persons were worth to them beyond what the things cost to make, and who ended up
        with it. The first number does not depend on prices: a discount moves value from sellers to buyers and
        creates none. So it is the one to compare two ways of organizing the same market by."""
        mine = [d for d in self.deals if d["buyer_role"] == "person" and d["status"] == "completed"]
        cost = sum((d["cost"] or 0.0) * d["quantity"] for d in mine if d["kind"] == PHYSICAL)
        worth, paid = sum(d["worth"] for d in mine), sum(d["amount"] for d in mine)
        persons = {self.principals[c.did].key.did for c in self.consumers} | {c.did for c in self.consumers}
        to_platform = to_referrers = fees = 0.0
        for s in settlements.values():
            if s["status"] == "released" and s["buyer"] in persons:
                fees += s["escrowFee"]
                for sp in s["splits"]:
                    if self.platform is not None and sp["to"] == self.platform.did:
                        to_platform += sp["amount"]
                    elif sp["role"] == "referrer":
                        to_referrers += sp["amount"]
        makers = [n for n in self.both if self.meta[n.did]["role"] == "maker"]
        return {"value_created": round(worth - cost, 2), "to_persons": round(worth - paid, 2),
                "to_sellers": round(paid - cost - to_platform - to_referrers - fees, 2), "to_platform": round(to_platform, 2),
                "to_referrers": round(to_referrers, 2), "to_escrows": round(fees, 2),
                "goods_made_at_cost": round(sum(n.seller.metrics.counters.get("made_at_cost", 0.0) for n in makers), 2),
                "goods_made_and_not_sold_at_cost": round(sum(self._shelf(n.seller)["unsold_at_cost"] for n in makers), 2)}

    def _prices(self) -> dict:
        """What persons paid for goods they needed, against the price on the label. (Comparing two sellers' final
        prices should show here before it shows anywhere else.)"""
        needs = [d for d in self.deals if d["status"] == "completed" and d["buyer_role"] == "person"
                 and d["why"] == "need" and d["kind"] == PHYSICAL and d["list_price"]]
        several = [d for d in needs if d["quotes"] > 1]

        def mean(xs):
            return round(statistics.fmean(xs), 4) if xs else None
        return {"needs_paid_over_list": mean([d["unit_price"] / d["list_price"] for d in needs]),
                "with_several_quotes": mean([d["unit_price"] / d["list_price"] for d in several]),
                "with_one_quote": mean([d["unit_price"] / d["list_price"] for d in needs if d["quotes"] <= 1]),
                "share_with_several_quotes": mean([1.0 if d["quotes"] > 1 else 0.0 for d in needs])}

    def _models(self) -> dict:
        """Agents that have a model (that reads, or that decides) next to agents that have none, in the same market in the same week.
        Who has a model was drawn at random; still, two groups of thirty people differ by chance, so one run says little."""
        def persons(which: list) -> dict:
            n, total = max(1, len(which)), sum((self.by_person[c.did] for c in which), Counter())
            needs = [x for x in self.need_log.values() if x["consumer"] in {c.did for c in which} and x["round"] <= len(self.rounds) - 3]
            return {"persons": len(which), "surplus_per_person": round(total["surplus"] / n, 2), "spent_per_person": round(total["spent"] / n, 2),
                    "purchases_per_person": round(total["purchases"] / n, 2), "shown_per_person": round(total["shown"] / n, 1),
                    "liked_of_shown": round(total["liked"] / max(1, total["shown"]), 4),
                    "mean_relevance": round(total["relevance"] / max(1, total["shown"]), 4),
                    "needs_met": round(sum("satisfied" in x for x in needs) / len(needs), 3) if needs else None,
                    # of how many: a ratio over three people says nothing without it (the fifteenth verification read 0.9 as nine of ten by its own probe)
                    "needs_met_of": [sum("satisfied" in x for x in needs), len(needs)]}

        def makers(which: list) -> dict:
            acc, rej = (sum(m.metrics.counters.get(k, 0) for m in which) for k in ("feedback_accept", "feedback_reject"))
            shelf = [self._shelf(m) for m in which]
            return {"makers": len(which), "acceptance": round(acc / (acc + rej), 4) if acc + rej else None,
                    "units_sold": sum(s["units_sold"] for s in shelf), "units_unsold": sum(s["units_unsold"] for s in shelf)}
        with_model = lambda x: isinstance(x.brain, LLMBrain) or getattr(x, "text_reader", None) is not None   # noqa: E731
        thinking = [f for f in [*self.consumers, *(n.seller for n in self.both if n.seller)] if with_model(f)]
        makes = [n.seller for n in self.both if self.meta[n.did]["role"] == "maker"]
        clients = {id(c): c for f in thinking for c in (getattr(f.brain, "client", None), f.text_reader.client if getattr(f, "text_reader", None) else None) if c is not None}
        return {"share_asked_for": self.cfg.llm, "what_for": "reads and decides" if self.cfg.llm_decides else "reads",
                "persons": {"model": persons([c for c in self.consumers if with_model(c)]),
                            "rules": persons([c for c in self.consumers if not with_model(c)])},
                "makers": {"model": makers([m for m in makes if with_model(m)]), "rules": makers([m for m in makes if not with_model(m)])},
                **{k: int(sum(f.metrics.counters.get(name, 0) for f in thinking)) for k, name in (
                    ("calls", "llm_calls"), ("texts_read", "texts_read"), ("readings_failed", "reader_failed"), ("decisions", "llm_decisions"),
                    ("vetoed", "llm_vetoed"), ("fallbacks", "llm_fallbacks"))},
                "endpoint": [c.summary() for c in clients.values()],
                "records": self.llm_log.written + len(self.llm_log.records) if self.llm_log else 0}

    def _people(self) -> dict:
        """Who met whom through their agents, and whether the agents were right about them."""
        def alike(a: str, b: str) -> float:
            x, y = self.principals[a].affinity, self.principals[b].affinity   # type: ignore[attr-defined]
            dot = sum(x[c] * y[c] for c in ALL_CATS)
            return dot / math.sqrt(sum(v * v for v in x.values()) * sum(v * v for v in y.values()))

        def mean(xs):
            return round(statistics.fmean(xs), 4) if xs else None
        out = [c for c in self.consumers if c.social is not None]
        if not out:
            return {"open_to_it": 0}
        met = {frozenset((c.did, d)) for c in out for d in c.social.made}
        pairs = [frozenset((a.did, b.did)) for i, a in enumerate(out) for b in out[i + 1:]
                 if a.region == b.region and set(a.social.prefs.languages) & set(b.social.prefs.languages)]
        total = lambda k: int(sum(c.metrics.counters.get(k, 0) for c in out))   # noqa: E731
        both = sum(1 for p in met if all(next(c for c in out if c.did == d).social.contacts.get((set(p) - {d}).pop()) for d in p))
        return {"open_to_it": len(out), "suggested": total("people_suggested"), "requests_sent": total("friend_requests_sent"),
                "requests_shown": total("friend_requests_shown"), "requests_filtered": total("friend_requests_filtered"),
                "friendships": len(met), "with_details_on_both_sides": both,
                "alike_met_through_agents": mean([alike(*p) for p in met]),
                "alike_any_two_who_could_have_met": mean([alike(*p) for p in pairs]),
                "alike_knew_each_other_before": mean([alike(*p) for p in self.met_before]),
                "requests_shown_per_person_per_week": round(total("friend_requests_shown") / len(out), 2)}

    def _network(self) -> dict:
        """What the network costs each agent. If it grows with the number of agents, the design does not scale."""
        def spread(values: list[float]) -> dict:
            v = sorted(values)
            return {"mean": round(statistics.fmean(v), 1), "median": round(statistics.median(v), 1),
                    "max": round(v[-1], 1)} if v else {}

        per_role: dict[str, list[AgoraAgent]] = defaultdict(list)
        here = [a for a in self.agents if not self.meta.get(a.did, {}).get("gone")]   # (names that were given up are not agents)
        for a in here:
            role = self.buyer_role.get(a.did) or self.meta.get(a.did, {}).get("role") or a.role
            per_role[role].append(a)
        n = max(1, self.cfg.agents * len(self.rounds))
        sent = sum(a.count("a2a_sent") for a in self.agents)
        size = sum(a.client.bytes_sent + a.client.bytes_received for a in self.agents)
        return {
            "a2a_messages_per_agent_round": round(sent / n, 2),
            "kilobytes_per_agent_round": round(size / n / 1000, 1), "megabytes": round(size / 1e6, 1),
            "signatures_checked_per_agent_round": round(crypto.STATS["checked"] / n, 1),
            "distinct_objects": len(object_store.SHARED._items),
            "objects_held": spread([sum(a.store._count.values()) for a in here]),
            "objects_held_by_role": {r: round(statistics.fmean(sum(a.store._count.values()) for a in xs), 1)
                                     for r, xs in sorted(per_role.items())},
            "peers": spread([len(a.peers) for a in here]),
            "shares_taken": {f"{of}, 1 in {2 ** k}": n for (of, k), n in sorted(Counter((of, k) for a in self.agents for (_, of), k in a.store.shares.items()).items())},
            "asked_around_per_agent": round(sum(a.count("finds") for a in self.agents) / self.cfg.agents, 2),
            "gossip_objects_received_per_agent": round(sum(a.count("gossip_objects_received") for a in self.agents) / self.cfg.agents, 1),
        }

    # ---- sections added in v0.3 ------------------------------------------------
    def _first_principle(self) -> dict:
        """Who set each deal in motion, and what the two kinds of initiative cost and achieved."""
        done = [d for d in self.deals if d["status"] == "completed"]
        cutoff = len(self.rounds) - 3
        needs = [n for n in self.need_log.values() if n["round"] <= cutoff]
        sat = [n for n in needs if "satisfied" in n]
        proposals = sum(m.metrics.counters.get("proposals", 0) for m in self.sellers)
        accepted = sum(m.metrics.counters.get("feedback_accept", 0) for m in self.sellers)
        rejected = sum(m.metrics.counters.get("feedback_reject", 0) for m in self.sellers)
        pull = Counter()
        for b in self.buy_faces:
            for k in ("search_local", "x_retrieve", "query_producers", "ask_peers", "ask_reviewers"):
                pull[k] += b.skills.calls[k]
            pull["intents"] += int(b.metrics.counters.get("intents", 0))
        persons = [d for d in done if d["buyer_role"] == "person"]
        return {
            "deals": len(done),
            "deals_by_first_touch": dict(Counter(d["first"] for d in done)),
            "deals_by_last_touch": dict(Counter(d["last"] for d in done)),
            "gmv_by_first_touch": {k: round(v, 2) for k, v in _sum_by(done, "first", "amount").items()},
            "persons_deals_by_first_touch": dict(Counter(d["first"] for d in persons)),
            "seller_initiative": {"proposals_sent": int(proposals), "accepted": int(accepted), "rejected": int(rejected),
                                  "acceptance": round(accepted / (accepted + rejected), 4) if accepted + rejected else None,
                                  "proposals_per_deal_it_started": round(proposals / max(1, sum(
                                      1 for d in done if d["first"] == "seller-push")), 1)},
            "buyer_initiative": {**{k: int(v) for k, v in pull.items()},
                                 "lookups_per_deal_it_started": round(sum(pull.values()) / max(1, sum(
                                     1 for d in done if d["first"] == "buyer-pull")), 1)},
            "needs": {"created": len(needs), "met": len(sat),
                      "fulfilment": round(len(sat) / len(needs), 3) if needs else None,
                      # a round is the simulation's unit of time: 0 = met in the round the need came up
                      "median_rounds_waited": statistics.median(n["satisfied_round"] - n["round"] for n in sat) if sat else None,
                      "met_in_the_same_round": round(sum(1 for n in sat if n["satisfied_round"] == n["round"]) / len(sat), 3) if sat else None},
            # (of all that was ordered, also what came to its end after the last round)
            "persons_surplus": round(sum(d["worth"] - d["amount"] for d in persons), 2),
            "persons_surplus_from_needs": round(sum(d["worth"] - d["amount"] for d in persons if d["why"] == "need"), 2),
            "persons_surplus_from_browsing": round(sum(d["worth"] - d["amount"] for d in persons if d["why"] != "need"), 2),
            "persons_spent": round(sum(d["amount"] for d in persons), 2),
            "agents_with_both_drives": len(self.both),
            "agents_that_both_sold_and_bought": sum(
                1 for n in self.both if any(d["seller"] == n.did for d in done) and any(d["buyer"] == n.did for d in done)),
        }

    def _quadrants(self) -> dict:
        """Goods and information, each produced and consumed: who bought what, from whom."""
        done = [d for d in self.deals if d["status"] == "completed"]
        out: dict = {}
        for kind in (PHYSICAL, INFORMATION):
            rows = {}
            for d in done:
                if d["kind"] != kind:
                    continue
                key = f"{d['seller_role']} -> {d['buyer_role']}"
                row = rows.setdefault(key, {"deals": 0, "amount": 0.0, "units": 0})
                row["deals"] += 1
                row["amount"] = round(row["amount"] + d["amount"], 2)
                row["units"] += d["quantity"]
            out[kind] = rows
        let_through = Counter()
        for s in self.sellers:   # most information is free and is read, not bought: count what buyers' agents let through
            role = self.meta[s.did]["role"]
            if self.meta[s.did]["kind"] == INFORMATION:
                let_through[role] += int(s.metrics.counters.get("feedback_accept", 0))
        out["information_proposals_let_through"] = dict(let_through)
        return out

    def _both_drives(self, settlements: dict) -> list[dict]:
        """Two ledgers per agent that both sells and buys."""
        out = []
        done = [d for d in self.deals if d["status"] == "completed"]
        for n in self.both:
            sold = [s for s in settlements.values() if s["merchant"] == n.did and s["status"] == "released"]
            bought = [d for d in done if d["buyer"] == n.did]
            role = self.meta[n.did]["role"]
            row = {"name": n.name, "role": role,
                   "sold_deals": len(sold),
                   "sold_revenue": round(sum(sp["amount"] for s in sold for sp in s["splits"] if sp["role"] == "merchant"), 2),
                   "bought_deals": len(bought), "bought_spend": round(sum(d["amount"] for d in bought), 2),
                   "proposals_sent": int(n.seller.metrics.counters.get("proposals", 0)),
                   "lookups": int(sum(n.buyer.skills.calls[k] for k in ("search_local", "x_retrieve", "query_producers",
                                                                         "ask_peers", "ask_reviewers")))}
            if role == "maker":
                cogs = sum((d["cost"] or 0.0) * d["quantity"] for d in done if d["seller"] == n.did)
                row["gross_margin_on_goods_sold"] = round(row["sold_revenue"] - cogs, 2)
                row.update(self._shelf(n.seller))
            out.append(row)
        return out

    @staticmethod
    def _shelf(seller: MerchantAgent) -> dict:
        """What a maker ends the run holding: goods made and not sold, inputs bought and not used."""
        shelf, coming = [lst for lst in seller.listings.values() if lst.kind == PHYSICAL], [b["listing"] for b in seller.workshop.values()]
        return {"units_sold": int(seller.metrics.counters.get("units_sold", 0) - seller.metrics.counters.get("units_taken_back", 0)),
                # what is made to order is made when it is paid for: an offer of it that nobody took is nothing on a shelf and nothing spent (v0.7)
                # (and what is still being made for the shelf has cost its maker what it costs)
                "units_unsold": int(sum(lst.made_yet() for lst in shelf) + sum(lst.inventory for lst in coming)),
                "unsold_at_cost": round(sum(lst.made_yet() * lst.cost for lst in shelf) + sum(lst.inventory * lst.cost for lst in coming), 2),
                "inputs_left": int(sum(seller.stock.values())),
                "markdowns": int(seller.metrics.counters.get("markdowns", 0))}

    def _supply_chain(self) -> dict:
        ins = [d for d in self.deals if d["status"] == "completed" and d["purpose"] == "input"]
        goods = [d for d in ins if d["kind"] == PHYSICAL]
        makers = [n for n in self.both if self.meta[n.did]["role"] in ("maker", "media")]
        return {
            "input_orders": len(ins), "goods_lots": len(goods), "goods_units": sum(d["quantity"] for d in goods),
            "goods_spend": round(sum(d["amount"] for d in goods), 2),
            "datasets_bought": len(ins) - len(goods),
            "data_spend": round(sum(d["amount"] for d in ins if d["kind"] == INFORMATION), 2),
            "mean_discount_off_list": round(statistics.fmean(1 - d["unit_price"] / d["list_price"] for d in goods), 4) if goods else None,
            "quotes_compared_per_order": round(statistics.fmean(d["quotes"] for d in goods), 2) if goods else None,
            "production_blocked": int(sum(n.seller.metrics.counters.get("production_blocked", 0) for n in makers)),
            "production_blocked_makers": int(sum(n.seller.metrics.counters.get("production_blocked", 0) for n in makers
                                                 if self.meta[n.did]["role"] == "maker")),
            "shortages_reported": int(sum(n.metrics.counters.get("shortages", 0) for n in makers)),
            "input_needs_opened": int(sum(n.metrics.counters.get("input_needs", 0) for n in makers)),
            "orders_by_first_touch": dict(Counter(d["first"] for d in ins)),
            # what the makers ended the run holding: capital tied up in goods nobody bought yet
            **{f"makers_{k}": round(sum(self._shelf(n.seller)[k] for n in makers if self.meta[n.did]["role"] == "maker"), 2)
               for k in ("units_sold", "units_unsold", "unsold_at_cost", "inputs_left", "markdowns")},
        }

    def _reviewers(self, settlements: dict) -> dict:
        rows = []
        for n in self.labs:
            lab: Lab = self.principals[n.did]  # type: ignore[assignment]
            tested = [e for e in lab.log if e["status"] == "completed"]
            income = sum(sp["amount"] for s in settlements.values() if s["status"] == "released"
                         for sp in s["splits"] if sp["role"] == "referrer" and sp["to"] == n.did)
            trusted = [c for c in self.consumers if n.did in c.reviewers]
            resold = sum(sp["amount"] for s in settlements.values() if s["merchant"] == n.did and s["status"] == "released"
                         for sp in s["splits"] if sp["role"] == "merchant")
            rows.append({
                "name": n.name, "honest": self.meta[n.did]["honest"], "samples_bought": len(tested),
                "samples_resold_for": round(resold, 2),
                "samples_returned": sum(1 for e in lab.log if e["status"] == "refunded"),
                "sample_spend": round(sum(e["paid"] for e in tested), 2),
                "reports": int(n.seller.metrics.counters.get("reports", 0)),
                "mean_abs_error": round(statistics.fmean(abs(e["score"] - e["truth"]) for e in tested), 3) if tested else None,
                "asked_for_evidence": int(n.seller.metrics.counters.get("evidence_queries", 0)),
                "reports_pitched": int(n.seller.metrics.counters.get("proposals", 0)),
                "referral_income": round(income, 2),
                "sales_it_referred": sum(1 for s in settlements.values() if s["status"] == "released" and any(
                    sp["to"] == n.did and sp["role"] == "referrer" for sp in s["splits"])),
                "relied_on_by": len(trusted),
                "mean_weight_among_persons": round(statistics.fmean(
                    c.memory.lab_weight(n.did, n.did in c.reviewers) for c in self.consumers), 3)})
        goods = [d for d in self.deals if d["buyer_role"] == "person" and d["kind"] == PHYSICAL and d["why"] == "need"]
        done = [d for d in goods if d["status"] == "completed"]
        return {
            "reviewers": rows,
            "persons_goods_bought_for_needs": len(done),
            "mean_true_quality_bought": round(statistics.fmean(d["quality"] for d in done), 4) if done else None,
            "share_bought_with_test_results": round(statistics.fmean(1.0 if d["tested"] else 0.0 for d in done), 3) if done else None,
            "refunded_need_purchases": len(goods) - len(done),
            "bought_via_reviewer_endorsement": sum(1 for d in done if d["last"] == "reviewer"),
            "evidence_requests": int(sum(c.metrics.counters.get("evidence_asked", 0) for c in self.consumers)),
        }

    async def close(self) -> None:
        if self.llm_log is not None and self.llm_log.path is not None:
            self.llm_log.flush()
        if self.cfg.transport == "http":
            await self.servers.stop()
        await self.http.aclose()
        clock.set_clock(clock.Clock())
        ids.seed(None)
        object_store.SHARED = object_store._Shared()


def _sum_by(rows: list[dict], key: str, value: str) -> dict:
    out: dict = defaultdict(float)
    for r in rows:
        out[r[key]] += r[value]
    return dict(out)


def spearman(x: list[float], y: list[float]) -> float:
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r

    if len(x) < 3:
        return float("nan")
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")
