from customers import read_customers
from distances import distance, norm
from operations import scale
from similarity import cosine

names, purchases = read_customers("customers.csv")
lindalva = purchases[0]
u = scale(1 / norm(lindalva), lindalva)
for i in [1, 2]:
    v = scale(1 / norm(purchases[i]), purchases[i])
    print(names[i], f"{distance(u, v) ** 2:.4f}",
          f"{2 - 2 * cosine(lindalva, purchases[i]):.4f}")
