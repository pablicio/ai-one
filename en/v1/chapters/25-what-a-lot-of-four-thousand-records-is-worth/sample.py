import math

from collection import ivo_collection
from summary import std_dev, mean

records = ivo_collection(1971)
glass = [v for v in records if v >= 300]  # the glass cabinet
shelves = [v for v in records if v < 300]  # the rest

sample = shelves[::20]  # one record in twenty
n, N = len(sample), len(shelves)
m = mean(sample)
error = std_dev(sample) / math.sqrt(n)
print(f"glass cabinet: {len(glass)} records,"
      f" ${sum(glass)}")
print(f"sample: {n} of {N} records, mean ${m:.2f}, "
      f"standard error ${error:.2f}")
low, high = N * (m - 2 * error), N * (m + 2 * error)
print(f"shelves: between ${low:.0f} and ${high:.0f}")
print(f"lot: between ${sum(glass) + low:.0f} "
      f"and ${sum(glass) + high:.0f}")
