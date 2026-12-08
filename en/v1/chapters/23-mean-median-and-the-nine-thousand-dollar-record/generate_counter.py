import random

PRICES = [40, 55, 60, 65, 70, 75, 85, 89.9, 95, 110, 120, 130,
          150]


def month_sales(seed, how_many):
    # each sale takes 1 to 3 records at typical prices
    random.seed(seed)
    sales = []
    for _ in range(how_many):
        total = 0
        for _ in range(random.randint(1, 3)):
            total += random.choice(PRICES)
        sales.append(round(total, 2))
    return sales
