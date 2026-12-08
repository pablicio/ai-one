import random


def grades_and_prices(seed, how_many):
    # used records sold: condition grade and sale price
    random.seed(seed)
    pairs = []
    for _ in range(how_many):
        grade = random.randint(3, 10)
        price = 13 * grade - 12 + random.gauss(0, 9)
        pairs.append((grade, round(price)))
    return pairs
