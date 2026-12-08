from catalog import read_catalog

titles, vectors = read_catalog("catalog.csv")
print(len(titles), "records,", len(vectors[0]), "numbers each")
for title, v in zip(titles[:6], vectors[:6]):
    print(f"{title:25s} {v}")
