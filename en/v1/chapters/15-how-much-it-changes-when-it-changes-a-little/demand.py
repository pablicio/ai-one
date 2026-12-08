import math


def demand(price):
    # reissues sold per month, from 2024–2026 sales
    return 500 * math.exp(-0.02 * price)
