from catalog import read_catalog
from operations import add, scale

titles, vectors = read_catalog("catalog.csv")
diff = add(vectors[0], scale(-1, vectors[3]))
for value in diff:
    print(f"{value:8.2f}")
