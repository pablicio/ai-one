import random

random.seed(2027)
p = 116 / 2840  # February fraction, from the door counter

for n in [10, 100, 1_000, 10_000, 100_000]:
    purchases = 0
    for _ in range(n):
        if random.random() < p:
            purchases += 1
    print(f"{n:7,d} visitors: {purchases:6,d} purchases, "
          f"frequency {purchases / n:.4f}")
print(f"probability used: {p:.4f}")
