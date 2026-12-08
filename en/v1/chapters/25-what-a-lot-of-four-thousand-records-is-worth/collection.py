import random


def ivo_collection(seed):
    # the resale value, in dollars, of each of the 4,200 records
    random.seed(seed)
    records = []
    for _ in range(4200):
        luck = random.random()
        if luck < 0.55:
            value = random.randint(5, 25)      # common
        elif luck < 0.90:
            value = random.randint(25, 70)     # sought-after
        elif luck < 0.995:
            value = random.randint(70, 290)    # rare
        else:
            value = random.randint(300, 2500)  # extremely rare
        records.append(value)
    return records
