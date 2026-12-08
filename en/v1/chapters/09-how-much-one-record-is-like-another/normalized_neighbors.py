from catalog import read_catalog
from distances import distance
from normalize import normalize

titles, vectors = read_catalog("catalog.csv")
normals, mins, maxs = normalize(vectors)
target = 12

pairs = []
for i in range(len(normals)):
    if i != target:
        d = distance(normals[target], normals[i])
        pairs.append((d, titles[i]))
pairs = sorted(pairs)

print("similar to", titles[target], "(normalized)")
for d, title in pairs[:3]:
    print(f"  {d:6.3f}  {title}")
print("normalized price of Frevo on Frenchmen:",
      round(normals[0][5], 3))
print("normalized price of Chamber Jazz:",
      round(normals[6][5], 3))
