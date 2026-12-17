"""Port of ``xai-value-model/`` (scoring.rs, weights.rs) with a commerce action space.

    Final Score = sum_i weight_i * P(action_i)   (+ weight_dwell_time * E[dwell seconds])

then ``offset_score`` (negative scores squeezed below NEGATIVE_SCORES_OFFSET),
author diversity decay, out-of-network discount and a new-producer exploration
bonus, exactly as ``compute_value_scores_with_adjustment`` does.

Weights for actions X also has are X's production defaults from
home-mixer/params/param.rs and vm-ranker/params.rs (at x-algorithm 716b683 the
two files carry the same values; vm-ranker is the service that computes the
production value-model score). Commerce actions (inquire, purchase, return) are
ours. Diversity/OON defaults (decay 0.5, floor 0.25, OON factor 0.75) are the
defaults of vm-ranker/params.rs (EnableAuthorDiversity, AuthorDiversityDecay,
AuthorDiversityFloor, OonWeightFactor); they equal the 2023 twitter/the-algorithm
values AuthorDiversityDecayFactor, AuthorDiversityFloor and
OutOfNetworkScaleFactorParam.

Engagement-ineligible heads (vm-ranker/scoring/value_model.rs
``exclude_ineligible_heads``, x-algorithm 716b683): when a post carries a
PROMOTES_REPLIES / PROMOTES_SHARES / PROMOTES_CLICKS safety label
(home-mixer/scorers/vm_ranker_engagement_labels.rs), the matching reply / share /
click head is left out of the weighted sum, so engagement bait cannot buy rank
with the very engagement it solicits. Here the labels come from the labelers the
principal subscribes to (``ENGAGEMENT_INELIGIBLE_LABELS``).

The weights belong to the principal: a user who wants fewer impulse buys or
less doom-scrolling edits them, nobody else does.
"""

from __future__ import annotations

from dataclasses import dataclass, field

NEGATIVE_SCORES_OFFSET = 0.001  # weights.rs

BINARY_ACTIONS = [
    "click", "dwell", "favorite", "reply", "repost", "share", "follow_author",   # X heads
    "inquire", "purchase",                                                       # commerce (ours)
    "not_interested", "mute_author", "block_author", "report", "not_dwelled",    # X negatives
    "return",                                                                    # commerce negative (ours)
]
CONTINUOUS_ACTIONS = ["dwell_time"]
NEGATIVE_ACTIONS = {"not_interested", "mute_author", "block_author", "report", "not_dwelled", "return"}

X_DEFAULT_WEIGHTS = {  # home-mixer/params/param.rs and vm-ranker/params.rs @ 716b683
    "click": 0.274, "dwell": 0.05, "favorite": 0.708, "reply": 5.0, "repost": 1.0, "share": 2.118,
    "follow_author": 4.0,
    # NotInterestedWeight: -53.07 (home-mixer) / -47.52 (vm-ranker) @ 9081b33 -> -61.8 in both @ 716b683
    "not_interested": -61.8,
    "mute_author": -58.8, "block_author": -31.2, "report": -234.0, "not_dwelled": -0.02,
}
COMMERCE_DEFAULT_WEIGHTS = {"inquire": 3.0, "purchase": 12.0, "return": -40.0}

# Labeler label -> heads it makes ineligible. vm-ranker/scoring/value_model.rs (exclude_ineligible_heads) and
# home-mixer/scorers/vm_ranker_engagement_labels.rs: PROMOTES_REPLIES -> reply, PROMOTES_SHARES -> share (+ the
# DM / copy-link share heads we do not have), PROMOTES_CLICKS -> click (+ click dwell time, which we do not have).
ENGAGEMENT_INELIGIBLE_LABELS: dict[str, tuple[str, ...]] = {
    "promotes-replies": ("reply",),
    "promotes-shares": ("share",),
    "promotes-clicks": ("click",),
}


def ineligible_heads(labels: list[dict]) -> frozenset[str]:
    """Heads to leave out for an item carrying these labels (presence is enough, as upstream)."""
    out: set[str] = set()
    for lab in labels:
        out.update(ENGAGEMENT_INELIGIBLE_LABELS.get(lab.get("label", ""), ()))
    return frozenset(out)


def _default_weights() -> dict[str, float]:
    return {**X_DEFAULT_WEIGHTS, **COMMERCE_DEFAULT_WEIGHTS}


@dataclass
class ValueModelWeights:
    weights: dict[str, float] = field(default_factory=_default_weights)
    cont_dwell_time: float = 0.0075  # ContDwellTimeWeight
    enable_author_diversity: bool = True
    author_diversity_decay: float = 0.5
    author_diversity_floor: float = 0.25
    oon_weight: float = 0.75
    # oon_rescore_in_network_replies_retweets: false in home-mixer's local fallback scorer
    # (home-mixer/scorers/value_model.rs), true in vm-ranker/params.rs. We keep the fallback's value.
    oon_rescore_in_network_reposts: bool = False
    new_producer_bonus: float = 0.15
    new_producer_threshold: int = 3   # verified sales + endorsements below this count as "new"
    # vm-ranker/params.rs ExcludeIneligibleEngagementHeads (new in 716b683, default true)
    exclude_ineligible_engagement_heads: bool = True

    def positive_sum(self) -> float:
        return sum(w for a, w in self.weights.items() if a not in NEGATIVE_ACTIONS)

    def negative_sum(self) -> float:
        return -sum(w for a, w in self.weights.items() if a in NEGATIVE_ACTIONS)

    def total_sum(self) -> float:
        return self.positive_sum() + self.negative_sum()


def weighted_terms(w: ValueModelWeights, scores: dict[str, float],
                   ineligible: frozenset[str] = frozenset()) -> dict[str, float]:
    skip = ineligible if w.exclude_ineligible_engagement_heads else frozenset()
    terms = {a: 0.0 if a in skip else scores.get(a, 0.0) * wt for a, wt in w.weights.items()}
    terms["dwell_time"] = scores.get("dwell_time", 0.0) * w.cont_dwell_time
    return terms


def compute_weighted_score(w: ValueModelWeights, scores: dict[str, float],
                           ineligible: frozenset[str] = frozenset()) -> float:
    return sum(weighted_terms(w, scores, ineligible).values())


def offset_score(combined: float, w: ValueModelWeights) -> float:
    total = w.total_sum()
    if total == 0.0:
        return max(combined, 0.0)
    if combined < 0.0:
        return (combined + w.negative_sum()) / total * NEGATIVE_SCORES_OFFSET
    return combined + NEGATIVE_SCORES_OFFSET


def unoffset_score(weighted: float, w: ValueModelWeights) -> float:
    total = w.total_sum()
    if total == 0.0:
        return weighted
    if weighted < NEGATIVE_SCORES_OFFSET:
        return weighted / NEGATIVE_SCORES_OFFSET * total - w.negative_sum()
    return weighted - NEGATIVE_SCORES_OFFSET


def diversity_multiplier(decay: float, floor: float, k: float) -> float:
    return (1.0 - floor) * decay ** k + floor


def author_pool_counts(author_ids: list[str], ordering_scores: list[float]) -> list[int]:
    """How many higher-scored candidates share each candidate's author."""
    order = sorted(range(len(author_ids)), key=lambda i: ordering_scores[i], reverse=True)
    seen: dict[str, int] = {}
    counts = [0] * len(author_ids)
    for i in order:
        counts[i] = seen.get(author_ids[i], 0)
        seen[author_ids[i]] = counts[i] + 1
    return counts


def add_exploration_bonus(weighted: float, bonus: float, w: ValueModelWeights) -> float:
    if bonus == 0.0:
        return weighted
    return offset_score(unoffset_score(weighted, w) + bonus, w)


@dataclass
class ScoringInputs:
    author_id: str
    scores: dict[str, float]
    in_network: bool
    is_repost: bool = False
    exploration_bonus: float = 0.0
    ineligible_heads: frozenset[str] = frozenset()  # see ineligible_heads()


def compute_value_scores(w: ValueModelWeights, cands: list[ScoringInputs]) -> tuple[list[float], list[float]]:
    """Returns (weighted, final) like ValueScores in scoring.rs."""
    weighted = [offset_score(compute_weighted_score(w, c.scores, c.ineligible_heads), w) for c in cands]
    base = [add_exploration_bonus(s, c.exploration_bonus, w) for s, c in zip(weighted, cands)]
    if w.enable_author_diversity:
        counts = author_pool_counts([c.author_id for c in cands], base)
        div = [diversity_multiplier(w.author_diversity_decay, w.author_diversity_floor, k) for k in counts]
    else:
        div = [1.0] * len(cands)
    final = []
    for s, d, c in zip(base, div, cands):
        oon = (not c.in_network) or (w.oon_rescore_in_network_reposts and c.is_repost)
        final.append(s * d * (w.oon_weight if oon else 1.0))
    return weighted, final
