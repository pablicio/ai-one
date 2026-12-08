import random

import matplotlib.pyplot as plt

random.seed(2027)
p = 116 / 2840

purchases = 0
frequencies = []
for i in range(1, 10_001):
    if random.random() < p:
        purchases += 1
    frequencies.append(purchases / i)

plt.figure(figsize=(6, 3.5))
plt.plot(range(1, 10_001), frequencies)
plt.axhline(p, linestyle="--", color="0.4")
plt.xscale("log")
plt.xlabel("visitors (log scale)")
plt.ylabel("fraction who bought")
plt.savefig("frequencia.png", dpi=300, bbox_inches="tight")
print(f"after 10: {frequencies[9]:.3f};"
      f" after 10,000: {frequencies[-1]:.4f}")
