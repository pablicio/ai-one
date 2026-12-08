import math


def mean(values):
    return sum(values) / len(values)


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def variance(values):
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def std_dev(values):
    return math.sqrt(variance(values))


def percentile(values, p):
    # the smallest value with at least p% of the data up to it
    ordered = sorted(values)
    position = math.ceil(p / 100 * len(ordered))
    return ordered[max(position, 1) - 1]
