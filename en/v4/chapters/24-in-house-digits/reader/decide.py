"""Read or send to review: the cost rule."""
TEMPERATURE = 1.003   # the in-house reader's (ch. 24)
REVIEW = 0.16         # dollars per box: $118,000 / 738,000


def threshold(error_cost, review_cost=REVIEW):
    """Below this confidence, reviewing costs less than reading."""
    return 1 - review_cost / error_cost


def decide(logits, lim):
    """The reading, the confidence and whether the network can read alone."""
    p = (logits / TEMPERATURE).softmax(dim=1)
    confidence, reading = p.max(dim=1)
    return reading, confidence, confidence >= lim
