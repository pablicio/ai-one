import random

from collection import ivo_collection
from summary import std_dev, mean

shelves = [v for v in ivo_collection(1971) if v < 300]
N = len(shelves)
for n in [50, 209, 800]:
    random.seed(8)
    est = [N * mean(random.sample(shelves, n))
           for _ in range(2000)]
    print(f"sample of {n}: deviation of the estimates "
          f"${std_dev(est):.0f}")
