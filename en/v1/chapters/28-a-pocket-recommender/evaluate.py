from shop import generate_shop
from recommend import recommend, similarities

records, purchases = generate_shop(2027)
n = len(records)
train = [c[:-1] for c in purchases]  # minus the last purchase
hidden = [c[-1] for c in purchases]  # the last, to check

sim = similarities(train, n)
sales = [0] * n
for c in train:
    for d in c:
        sales[d] += 1
order = sorted(zip(sales, range(n)), reverse=True)
ranking = [d for _, d in order]

hits_rec = hits_pop = 0
for c, last in zip(train, hidden):
    if last in recommend(c, sim):
        hits_rec += 1
    if last in [d for d in ranking if d not in c][:10]:
        hits_pop += 1
print(f"hit rate at 10, recommender:  "
      f"{hits_rec / len(purchases):.3f}")
print(f"hit rate at 10, bestsellers:  "
      f"{hits_pop / len(purchases):.3f}")
