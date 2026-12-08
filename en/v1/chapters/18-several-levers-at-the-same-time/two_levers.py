import math

COST = 38.00


def profit(price, ad):
    # ad in $/month; the effect grows more and more slowly
    reach = 1 + 0.6 * (1 - math.exp(-ad / 400))
    sales = 500 * math.exp(-0.02 * price) * reach
    return (price - COST) * sales - ad


def gradient(f, x, y, h=1e-4):
    dx = (f(x + h, y) - f(x - h, y)) / (2 * h)
    dy = (f(x, y + h) - f(x, y - h)) / (2 * h)
    return dx, dy
