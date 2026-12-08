import math

from catalog import read_catalog
from normalize import normalize


def weighted_distance(u, v, weights):
    total = 0
    for a, b, w in zip(u, v, weights):
        total += w * (a - b) ** 2
    return math.sqrt(total)


titles, vectors = read_catalog("catalog.csv")
normals, mins, maxs = normalize(vectors)
weights = [1, 1, 3, 3, 3, 1]
pairs = []
for i in range(12):
    d = weighted_distance(normals[12], normals[i], weights)
    pairs.append((d, titles[i]))
for d, title in sorted(pairs)[:3]:
    print(f"  {d:6.3f}  {title}")
