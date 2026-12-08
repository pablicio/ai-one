from catalog import read_catalog
from operations import mean

titles, vectors = read_catalog("catalog.csv")
profile = mean([vectors[3], vectors[5], vectors[6]])
for value in profile:
    print(f"{value:8.2f}")
