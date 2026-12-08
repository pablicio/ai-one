import matplotlib.pyplot as plt

from shipping import shipping

weights = list(range(10, 4001, 10))
charges = []
for p in weights:
    charges.append(shipping(p))

plt.figure(figsize=(6, 3.5))
plt.step(weights, charges, where="post")
plt.xlabel("package weight (g)")
plt.ylabel("shipping ($)")
plt.savefig("frete_degraus.png", dpi=300, bbox_inches="tight")
print(len(weights), "weights, from", weights[0], "to", weights[-1],
      "grams")
print("highest shipping:", max(charges))
