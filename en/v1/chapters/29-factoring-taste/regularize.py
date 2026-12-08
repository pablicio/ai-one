from factorization import matrix, recommend_factors, train
from shop import generate_shop

records, purchases = generate_shop(2027)
train_set = [c[:-1] for c in purchases]
r = matrix(train_set, len(records))
for lam in [0, 3, 6]:
    p, q, b, h = train(r, k=6, eta=0.004, lam=lam,
                         epochs=300, seed=2)
    hits = sum(1 for c, t in enumerate(purchases)
                  if t[-1] in recommend_factors(c, train_set[c],
                                                 p, q, b))
    print(f"lambda {lam}: loss {h[-1]:.1f}, "
          f"hit {hits / len(purchases):.3f}")
