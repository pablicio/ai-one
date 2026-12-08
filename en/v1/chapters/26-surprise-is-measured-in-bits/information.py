import math


def surprise(p):
    # in bits: how many times chance p fits in half
    return -math.log2(p)


def entropy(distribution):
    # the average surprise of a distribution
    return sum(p * surprise(p) for p in distribution if p > 0)


def cross_entropy(predictions, occurred):
    # the average surprise of whoever predicted, given what occurred
    total = 0
    for q, actual in zip(predictions, occurred):
        total += surprise(q[actual])
    return total / len(occurred)
