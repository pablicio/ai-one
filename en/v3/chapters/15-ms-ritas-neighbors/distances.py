import numpy as np

draw = np.random.default_rng(1)
print("columns  nearest / farthest")
for columns in [2, 10, 100, 1000]:
    points = draw.normal(size=(1000, columns))
    d = np.sqrt(((points[1:] - points[0]) ** 2).sum(axis=1))
    print(f"{columns:7} {d.min() / d.max():24.2f}")
