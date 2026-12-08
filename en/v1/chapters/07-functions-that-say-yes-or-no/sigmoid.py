import math


def step(z):
    if z >= 0:
        return 1
    return 0


def sigmoid(z):
    # two forms, so we never compute exp of a large number
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)
