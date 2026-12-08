import random

import matplotlib.pyplot as plt

from distributions import poisson

random.seed(2403)
visits_per_hour = 1140       # Friday, 7 p.m. to 11 p.m.
p = 0.007                     # the site's conversion

orders_per_hour = []
for _ in range(2000):
    orders = 0
    for _ in range(visits_per_hour):
        if random.random() < p:
            orders += 1
    orders_per_hour.append(orders)

lam = visits_per_hour * p
above = sum(1 for x in orders_per_hour if x > 12) / 2000
formula = 1 - sum(poisson(k, lam) for k in range(13))
mean_hour = sum(orders_per_hour) / 2000
print(f"mean orders per hour: {mean_hour:.2f}")
print(f"more than 12 in an hour: simulation {above:.4f},"
      f" Poisson {formula:.4f}")

ks = list(range(0, 21))
plt.figure(figsize=(6, 3.5))
plt.hist(orders_per_hour, bins=[k - 0.5 for k in range(22)],
         density=True, color="0.85", edgecolor="0.4")
plt.plot(ks, [poisson(k, lam) for k in ks], marker="o")
plt.xlabel("orders in a peak hour")
plt.ylabel("proportion of hours")
plt.savefig("sextas.png", dpi=300, bbox_inches="tight")
