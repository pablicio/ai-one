from catalog import read_catalog

titles, vectors = read_catalog("catalog.csv")
names = ["year", "tempo", "energy", "acoustic", "dance",
         "price"]
rare = vectors[12]
frenchmen = vectors[0]
for name, a, b in zip(names, rare, frenchmen):
    print(f"{name:10s} {a:7.1f} {b:7.1f}"
          f"  difference² {(a - b) ** 2:10.2f}")
