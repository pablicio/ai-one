from catalog import read_catalog
from operations import add, scale

titles, vectors = read_catalog("catalog.csv")
total = add(vectors[8], vectors[11])
print(total)
print(scale(0.5, total))
