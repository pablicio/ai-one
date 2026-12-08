import math
import random

from collection import ivo_collection
from summary import std_dev, mean

records = ivo_collection(1971)
truth = sum(records)
random.seed(7)
hits = 0
for _ in range(2000):
    sample = random.sample(records, 209)
    m = mean(sample)
    error = std_dev(sample) / math.sqrt(209)
    if abs(4200 * m - truth) < 2 * 4200 * error:
        hits += 1
print(f"ranges that contain the true value: {hits / 2000:.3f}")
