import matplotlib.pyplot as plt

from factorization import matrix, recommend_factors, train
from shop import generate_shop

records, purchases = generate_shop(2027)
train_set = [c[:-1] for c in purchases]
r = matrix(train_set, len(records))
p, q, b, history = train(r, k=2, eta=0.004, lam=0.1,
                             epochs=300, seed=2)
print(f"loss: epoch 1 {history[0]:.1f}, "
      f"epoch 300 {history[-1]:.1f}")
hits = 0
for c, all_of in enumerate(purchases):
    if all_of[-1] in recommend_factors(c, train_set[c], p, q, b):
        hits += 1
print(f"hit rate at 10: {hits / len(purchases):.3f}")

plt.figure(figsize=(6, 3.5))
plt.plot(range(1, 301), history)
plt.xlabel("epoch")
plt.ylabel("loss")
plt.savefig("perda_fatoracao.png", dpi=300,
            bbox_inches="tight")
