import random

random.seed(1)
p = 116 / 2840
print(f"by the calculation: {p ** 3:.6f}")
groups = 100_000
all_of_them = 0
for _ in range(groups):
    a = random.random() < p
    b = random.random() < p
    c = random.random() < p
    if a and b and c:
        all_of_them += 1
print(f"simulating:         {all_of_them / groups:.6f}")
