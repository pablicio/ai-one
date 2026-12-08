from catalog import read_catalog
from distances import distance

titles, vectors = read_catalog("catalog.csv")
target = 12            # the rare frevo, last in the list

pairs = []
for i in range(len(vectors)):
    if i != target:
        d = distance(vectors[target], vectors[i])
        pairs.append((d, titles[i]))
pairs = sorted(pairs)

print("similar to", titles[target])
for d, title in pairs[:3]:
    print(f"  {d:7.1f}  {title}")
