import math


def binomial(k, n, p):
    # chance of k successes in n trials of chance p
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def poisson(k, lam):
    # chance of k events when the mean is lam
    return lam ** k * math.exp(-lam) / math.factorial(k)


def normal(x, mean, stddev):
    # the height of the normal curve at the point x
    z = (x - mean) / stddev
    return (math.exp(-z ** 2 / 2)
            / (stddev * math.sqrt(2 * math.pi)))
