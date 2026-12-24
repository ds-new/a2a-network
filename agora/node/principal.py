"""What the agent does on the principal's behalf when nobody is watching.

A ConsumerAgent asks its principal two things (PrincipalPolicy): how they react to
something the agent decided to show (``react``) and whether goods that arrived are
acceptable (``inspect``). In the simulation a synthetic person answers. A node runs
unattended, so AutoPrincipal answers with a fixed, conservative rule set. It is an
unattended-operation policy, not a model of a person: it does not try to guess what
the principal would feel, and it never spends money on impulse.
"""

from __future__ import annotations

from ..agents.consumer import Reaction
from ..mind.profile import UserProfile


class AutoPrincipal:
    """Unattended policy.

    * react: positive (click + favorite) only for categories the principal stated a
      liking for (weight >= ``like_threshold`` in [buy].likes); everything else is
      "not looked at". This keeps learning anchored to what the principal said.
    * wants_buy is always False: purchases happen only for explicit needs (from the
      config or POST /local/need), under the mandates the agent signed at start.
    * inspect: deliveries are accepted with a fixed rating (default 4 of 5); the
      agent's own checks (delivery receipt, content hash) still run before this.
    """

    def __init__(self, profile: UserProfile, *, like_threshold: float = 0.5, rating: int = 4):
        self.profile = profile
        self.like_threshold = like_threshold
        self.rating = max(1, min(5, int(rating)))
        self.liked = {c for c, w in profile.likes.items() if w >= like_threshold}

    def react(self, offer: dict, visibility: str) -> Reaction:
        cat = offer.get("category")
        if visibility in ("ALLOW", "NOTICE") and cat in self.liked and cat not in self.profile.dislikes:
            return Reaction(actions={"click", "favorite"}, dwell_time=60.0, wants_buy=False)
        return Reaction(actions={"not_dwelled"}, wants_buy=False)

    def inspect(self, offer: dict) -> tuple[bool, int]:
        return True, self.rating




class HumanPrincipal:
    """A person, who looks when they have time. Nothing is answered for them: what their agent let through waits
    on the node's page (agora/node/page.py), and goods that arrived wait with the money still in escrow, until
    they say something or the time for it is over ([principal].confirm_within_hours). What they asked for (needs)
    is bought without asking again: that is what the mandates they signed are for."""

    looks = True            # (there is somebody who can be asked)

    def react(self, offer: dict, visibility: str) -> None:
        return None

    def inspect(self, offer: dict) -> None:
        return None


__all__ = ["AutoPrincipal", "HumanPrincipal"]
