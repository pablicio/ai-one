import matplotlib.pyplot as plt

from shipping import shipping, package_weight

records = list(range(1, 11))
weights = []
charges = []
for n in records:
    p = package_weight(n)
    weights.append(p)
    charges.append(shipping(p))

plt.figure(figsize=(6, 3.5))
plt.plot(weights, charges, marker="o")
plt.xlabel("package weight (g)")
plt.ylabel("shipping ($)")
plt.savefig("frete_pontos.png", dpi=300, bbox_inches="tight")
print(len(weights), "points;", weights[0], "to", weights[-1],
      "grams")
