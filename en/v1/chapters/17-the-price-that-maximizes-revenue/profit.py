from demand import demand

COST = 38.00          # what the plant charges per copy


def profit(price):
    return (price - COST) * demand(price)


def revenue(price):
    return price * demand(price)
