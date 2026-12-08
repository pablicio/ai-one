import random

random.seed(3)
p = 116 / 2840
groups = 200_000
at_least_one = 0
three = 0
for _ in range(groups):
    bought = 0
    for person in range(3):
        chance = 0.30 if bought > 0 else p
        if random.random() < chance:
            bought += 1
    if bought >= 1:
        at_least_one += 1
    if bought == 3:
        three += 1
print(f"at least one: {at_least_one / groups:.4f}")
print(f"all three:    {three / groups:.5f}")
