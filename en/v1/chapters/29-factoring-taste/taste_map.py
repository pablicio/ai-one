import matplotlib.pyplot as plt

from factorization import matrix, train
from shop import generate_shop, genre

GENRES = ["frevo", "funk", "viola", "jazz"]
records, purchases = generate_shop(2027)
r = matrix([c[:-1] for c in purchases], len(records))
p, q, b, _ = train(r, k=2, eta=0.004, lam=0.1,
                     epochs=300, seed=2)

print(" " * 19, "frevo  funk viola  jazz")
for f in [0, 1]:
    values = sorted((q[d][f], d) for d in range(120))
    order = [d for _, d in values]
    ends = [("start", order[:15]), ("end", order[-15:])]
    for name, end in ends:
        names = [genre(records[d]) for d in end]
        n = [names.count(g) for g in GENRES]
        print(f"dimension {f + 1}, {name:6} "
              f"{n[0]:5} {n[1]:5} {n[2]:5} {n[3]:5}")

plt.figure(figsize=(5, 5))
for g, mark in zip(GENRES, ["o", "s", "^", "x"]):
    points = [q[d] for d in range(120)
              if genre(records[d]) == g]
    plt.scatter([x for x, _ in points], [y for _, y in points],
                marker=mark, color="black", label=g)
plt.xlabel("dimension 1")
plt.ylabel("dimension 2")
plt.legend()
plt.savefig("mapa_gosto.png", dpi=300, bbox_inches="tight")
