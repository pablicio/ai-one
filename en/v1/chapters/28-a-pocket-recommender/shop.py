import math
import random


def generate_shop(seed, n_records=120, n_customers=200):
    # each record has two hidden qualities, from -1 to 1:
    # how much it dances and how New Orleans it is; and a fame.
    # Each customer has a taste for each quality
    random.seed(seed)
    records = []
    for _ in range(n_records):
        dance = random.uniform(-1, 1)
        local = random.uniform(-1, 1)
        fame = random.gauss(0, 0.8)
        records.append((dance, local, fame))
    purchases = []
    for _ in range(n_customers):
        g_dance = random.uniform(-1, 1)  # taste for dance
        g_local = random.uniform(-1, 1)  # taste for New Orleans
        weights = [math.exp(3 * g_dance * d + 2 * g_local * p + f)
                 for d, p, f in records]
        how_many = random.randint(6, 16)
        customer = []
        while len(customer) < how_many:
            d = random.choices(range(n_records), weights)[0]
            if d not in customer:
                customer.append(d)
        purchases.append(customer)
    return records, purchases


def genre(record):
    # the shelf label Beto would give looking at the record
    dance, local, _ = record
    if dance > 0:
        return "frevo" if local > 0 else "funk"
    return "viola" if local > 0 else "jazz"
