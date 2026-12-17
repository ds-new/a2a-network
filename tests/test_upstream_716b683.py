"""Behaviour ported from xai-org/x-algorithm 9081b33 -> 716b683 (see docs/UPSTREAM.md)."""

import asyncio
from types import SimpleNamespace

import numpy as np
import pytest

from agora.ranking.for_you import (
    ContentDedupFilter,
    ContentDedupScorer,
    DppRerankScorer,
    RankingScorer,
    VFFilter,
    build_for_you_pipeline,
    content_keys,
)
from agora.ranking.phoenix_lite import PhoenixLite
from agora.ranking.pipeline import Candidate, CandidatePipeline, Scorer, Source, TopKScoreSelector
from agora.ranking.value_model import (
    NEGATIVE_SCORES_OFFSET,
    ScoringInputs,
    ValueModelWeights,
    compute_value_scores,
    compute_weighted_score,
    ineligible_heads,
    offset_score,
)


# --------------------------------------------------------------------------- value model defaults


def test_not_interested_weight_follows_upstream_param():
    # home-mixer/params/param.rs and vm-ranker/params.rs: NotInterestedWeight -> -61.8
    w = ValueModelWeights()
    assert w.weights["not_interested"] == -61.8
    # the offset for negative scores is normalised by the summed |negative weights|, which moves with it
    neg = 58.8 + 31.2 + 234.0 + 0.02 + 61.8 + 40.0
    assert w.negative_sum() == pytest.approx(neg)
    combined = -1.0
    assert offset_score(combined, w) == pytest.approx((combined + neg) / w.total_sum() * NEGATIVE_SCORES_OFFSET)


# --------------------------------------------------------------------------- engagement-ineligible heads


def test_ineligible_label_mapping():
    labs = [{"label": "promotes-replies", "severity": 0.4}, {"label": "promotes-clicks", "severity": 0.9},
            {"label": "scam-risk", "severity": 0.9}]
    assert ineligible_heads(labs) == frozenset({"reply", "click"})
    assert ineligible_heads([{"label": "promotes-shares"}]) == frozenset({"share"})
    assert ineligible_heads([]) == frozenset()


def test_ineligible_heads_are_left_out_of_the_weighted_score():
    # mirrors vm-ranker/scoring/mod.rs test ineligible_engagement_heads_are_left_out_of_the_score
    w = ValueModelWeights(weights={"favorite": 2.0, "reply": 4.0, "share": 1.0, "click": 1.0})
    p = {"favorite": 0.5, "reply": 0.2, "share": 0.1, "click": 0.3}
    reply, share, click = 4.0 * 0.2, 0.1, 0.3
    full = 2.0 * 0.5 + reply + share + click
    assert compute_weighted_score(w, p) == pytest.approx(full)
    assert compute_weighted_score(w, p, frozenset({"reply"})) == pytest.approx(full - reply)
    assert compute_weighted_score(w, p, frozenset({"share"})) == pytest.approx(full - share)
    assert compute_weighted_score(w, p, frozenset({"click"})) == pytest.approx(full - click)
    w.exclude_ineligible_engagement_heads = False
    assert compute_weighted_score(w, p, frozenset({"reply"})) == pytest.approx(full)


def test_ineligible_heads_flow_through_compute_value_scores():
    w = ValueModelWeights(weights={"reply": 5.0, "favorite": 1.0}, enable_author_diversity=False)
    p = {"reply": 0.4, "favorite": 0.1}
    cands = [ScoringInputs("a", p, True), ScoringInputs("b", p, True, ineligible_heads=frozenset({"reply"}))]
    weighted, final = compute_value_scores(w, cands)
    assert weighted[0] == pytest.approx(2.1 + NEGATIVE_SCORES_OFFSET)
    assert weighted[1] == pytest.approx(0.1 + NEGATIVE_SCORES_OFFSET)
    assert final == pytest.approx(weighted)


def _offer(oid, producer="p1", kind="physical", **extra):
    return {"offerId": oid, "producer": producer, "kind": kind, "category": "coffee", "title": oid,
            "description": "", "tags": [], "price": {"amount": 10.0, "currency": "USD"},
            "createdAt": 0.0, "expiresAt": 1e12, **extra}


def test_ranking_scorer_reads_engagement_labels_from_subscribed_labelers():
    agent = SimpleNamespace(rank_mode="x", weights=ValueModelWeights())
    scores = {"click": 0.5, "reply": 0.2, "favorite": 0.1}
    plain = Candidate("o1", "", _offer("o1"), "intent", phoenix_scores=dict(scores))
    bait = Candidate("o2", "", _offer("o2", producer="p2"), "intent", phoenix_scores=dict(scores))
    bait.features["labels"] = [{"label": "promotes-replies", "severity": 0.6}]
    asyncio.run(RankingScorer().score({"agent": agent}, [plain, bait]))
    w = agent.weights
    assert plain.weighted_score - bait.weighted_score == pytest.approx(w.weights["reply"] * 0.2)


# --------------------------------------------------------------------------- content dedup


def test_content_keys():
    paid = Candidate("a", "", _offer("a", kind="information", contentHash="h1"), "intent")
    free = Candidate("b", "", _offer("b", kind="information", content="same text"), "intent")
    item = Candidate("c", "", _offer("c", sku="sku7"), "intent")
    assert content_keys(paid) == ["offer:a", "hash:h1"]
    assert content_keys(free)[1].startswith("text:")
    assert content_keys(item) == ["offer:c", "sku:p1:sku7"]


class _Preset(Source):
    name = "preset"

    def __init__(self, items):
        self.items = items

    async def source(self, q):
        return list(self.items)


class _FixedScores(Scorer):
    name = "fixed"

    def __init__(self, scores):
        self.scores = scores

    async def score(self, q, cands):
        for c in cands:
            c.score = c.weighted_score = self.scores[c.offer_id]


def _cand(oid, rng, **offer_extra):
    c = Candidate(oid, "", _offer(oid, **offer_extra), "intent")
    c.features["item_tokens"] = [f"offer:{oid}"]
    c.features["text_vec"] = rng.normal(size=8)
    return c


def test_content_dedup_keeps_the_best_scored_copy_and_skips_dpp():
    # vm-ranker/scoring/content_dedup.rs: walk by score, drop any later candidate sharing a key
    rng = np.random.default_rng(0)
    cands = [
        _cand("orig", rng, producer="p1", kind="information", contentHash="H"),
        _cand("copy", rng, producer="p2", kind="information", contentHash="H"),  # same paid content, resold
        _cand("relist", rng, producer="p3", sku="s1"),
        _cand("relist2", rng, producer="p3", sku="s1"),                           # same producer, same SKU
        _cand("other_shop", rng, producer="p4", sku="s1"),                        # another shop's SKU: kept
        _cand("free1", rng, producer="p5", kind="information", content="tips"),
        _cand("free2", rng, producer="p6", kind="information", content="tips"),
    ]
    scores = {"orig": 0.4, "copy": 0.9, "relist": 0.5, "relist2": 0.3, "other_shop": 0.2, "free1": 0.6,
              "free2": 0.6}
    agent = SimpleNamespace(rank_mode="x", model=PhoenixLite(d=4, hidden=4, table_size=64, seed=0))
    pipe = CandidatePipeline("t", [], [_Preset(cands)], [], [], [_FixedScores(scores), ContentDedupScorer(),
                             DppRerankScorer(top_k=3)], TopKScoreSelector(len(cands)), [], [ContentDedupFilter()],
                             [], result_size=len(cands))
    res = asyncio.run(pipe.execute({"agent": agent}))
    kept = {c.offer_id for c in res.selected}
    assert kept == {"copy", "relist", "other_shop", "free1"}
    by_id = {c.offer_id: c for c in cands}
    assert by_id["orig"].features["content_dup_of"] == "copy"
    assert by_id["relist2"].features["content_dup_of"] == "relist"
    assert by_id["free2"].features["content_dup_of"] == "free1"  # equal scores: the earlier one wins
    assert "filtered:ContentDedupFilter" in by_id["orig"].reasons
    assert all("content_dup_of" not in c.features for c in res.selected)


def test_a_copy_flagged_as_fraud_cannot_take_the_clean_original_out_of_the_ranking():
    # our one deliberate difference from content_dedup.rs: visibility filtering runs after selection, so a
    # flagged copy that outscored the original would otherwise leave the viewer with neither
    rng = np.random.default_rng(2)
    orig = _cand("orig", rng, producer="author", kind="information", contentHash="H")
    copy = _cand("copy", rng, producer="thief", kind="information", contentHash="H")
    copy.features["labels"] = [{"label": "fraud", "severity": 0.9}]
    orig.score, copy.score = 0.4, 0.9
    asyncio.run(ContentDedupScorer().score({"agent": SimpleNamespace(rank_mode="x")}, [orig, copy]))
    assert "content_dup_of" not in orig.features and "content_dup_of" not in copy.features
    # an unflagged higher-scoring copy still wins, as upstream
    copy.features["labels"] = [{"label": "scam-risk", "severity": 0.4}]   # below the drop threshold
    asyncio.run(ContentDedupScorer().score({"agent": SimpleNamespace(rank_mode="x")}, [orig, copy]))
    assert orig.features.get("content_dup_of") == "copy"


def test_content_dedup_off_in_chronological_mode():
    rng = np.random.default_rng(1)
    a = _cand("a", rng, sku="s")
    b = _cand("b", rng, sku="s")
    a.score, b.score = 2.0, 1.0
    asyncio.run(ContentDedupScorer().score({"agent": SimpleNamespace(rank_mode="x")}, [a, b]))
    assert b.features.get("content_dup_of") == "a"
    assert ContentDedupScorer().enabled({"agent": SimpleNamespace(rank_mode="chronological")}) is False


def test_for_you_pipeline_stage_order():
    pipe = build_for_you_pipeline(5)
    names = [s.name for s in pipe.scorers]
    assert names.index("RankingScorer") < names.index("ContentDedup") < names.index("VMRanker")
    assert [type(f) for f in pipe.post_selection_filters] == [ContentDedupFilter, VFFilter]
