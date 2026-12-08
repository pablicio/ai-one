import math
import random

import matplotlib.pyplot as plt

from collection import ivo_collection
from summary import std_dev, mean

records = ivo_collection(1971)
shelves = [v for v in records if v < 300]
N = len(shelves)
truth = sum(shelves)       # only the simulation knows

random.seed(7)
estimates = []
hits = 0
for _ in range(2000):
    sample = random.sample(shelves, 209)
    m = mean(sample)
    error = std_dev(sample) / math.sqrt(209)
    estimates.append(N * m)
    if abs(N * m - truth) < 2 * N * error:
        hits += 1
print(f"true value of the shelves: ${truth}")
print(f"ranges that contain the true value: {hits / 2000:.3f}")

plt.figure(figsize=(6, 3.5))
plt.hist(estimates, bins=40, color="0.85", edgecolor="0.4")
plt.axvline(truth, color="black")
plt.xlabel("estimate of the value of the shelves ($)")
plt.ylabel("samples")
plt.savefig("estimativas.png", dpi=300, bbox_inches="tight")
