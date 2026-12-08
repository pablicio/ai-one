from shop import generate_shop
from recommend import recommend, similarities

records, purchases = generate_shop(2027)
train = [c[:-1] for c in purchases]
sim = similarities(train, len(records))
for n in [5, 10, 20]:
    hits = sum(1 for c, all_of in zip(train, purchases)
                  if all_of[-1] in recommend(c, sim, n))
    print(f"at {n:2}: {hits / len(purchases):.3f}")
