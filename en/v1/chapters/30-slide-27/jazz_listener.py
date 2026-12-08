from factorization import matrix, recommend_factors
from shop import generate_shop, genre
from slide27 import train_groove

GENRES = ["frevo", "funk", "viola", "jazz"]
records, purchases = generate_shop(2027)
train_set = [c[:-1] for c in purchases]
r = matrix(train_set, len(records))
no_fame = [0.0] * len(records)
for version in ["written", "complete"]:
    p, q = train_groove(r, k=3, eta=0.02, lam=0.01,
                          epochs=300, seed=2, version=version)
    recs = recommend_factors(1, train_set[1], p, q, no_fame)
    names = [genre(records[d]) for d in recs]
    n = [names.count(g) for g in GENRES]
    print(f"{version:9} frevo {n[0]}, funk {n[1]}, "
          f"viola {n[2]}, jazz {n[3]}")
