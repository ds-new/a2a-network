"""a2a-agora: a de-platformized network of agents for physical goods and information.

First principle: every agent can be an active seller and an active buyer at once.
With something to sell (goods or information) it takes the news of it to the agents
likely to want it; with something to buy it goes and gets the information on who has
it, at what price, and how good it is. Nobody waits for a platform to distribute.

The network is made of agents, each an A2A v1.0 endpoint with a self-certifying
did:key identity and one or both of two drives:

  * a buy drive decides from its principal's stated and learned tastes and current
    needs what to let in, what to look for, whose test results to weigh, which sellers
    to get a price from, what to buy and whom to tell;
  * a sell drive decides from the demand it can see what to make, at what price and
    whom to approach, and turns what production consumes into needs for the buy drive.

A person's agent, a manufacturer that buys its inputs, a reviewer that buys what it
tests, a writer who also shops: all are the same kind of thing. The ported X
recommender stack is a set of optional skills an agent may call, not the core.
Payment, escrow, logistics and moderation are independent, replaceable agents.
"""

__version__ = "0.3.0"
