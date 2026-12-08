from catalog import read_catalog
from operations import mean

titles, vectors = read_catalog("catalog.csv")
saturday = [vectors[0], vectors[1], vectors[9]]  # 1, 2 and 10
profile = mean(saturday)
for name, value in zip(["year", "tempo", "energy",
                        "acoustic", "dance", "price"], profile):
    print(f"{name:10s} {value:8.2f}")
