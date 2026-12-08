from catalog import read_catalog
from distances import manhattan
from normalize import normalize

titles, vectors = read_catalog("catalog.csv")
normals, mins, maxs = normalize(vectors)
pairs = []
for i in range(12):
    d = manhattan(normals[12], normals[i])
    pairs.append((d, titles[i]))
for d, title in sorted(pairs)[:3]:
    print(f"  {d:6.3f}  {title}")
