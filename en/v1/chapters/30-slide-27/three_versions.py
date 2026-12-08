from factorization import matrix, recommend_factors
from shop import generate_shop
from slide27 import train_groove

records, purchases = generate_shop(2027)
train_set = [c[:-1] for c in purchases]
r = matrix(train_set, len(records))
no_fame = [0.0] * len(records)
for version in ["written", "index", "complete"]:
    p, q = train_groove(r, k=3, eta=0.02, lam=0.01,
                          epochs=300, seed=2, version=version)
    hits = 0
    for c, all_of in enumerate(purchases):
        recs = recommend_factors(c, train_set[c], p, q, no_fame)
        if all_of[-1] in recs:
            hits += 1
    print(f"{version:9} hit rate at 10: "
          f"{hits / len(purchases):.3f}")
