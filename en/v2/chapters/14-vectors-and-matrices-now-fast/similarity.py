import math
import time

import numpy as np

daily = np.load("data/processed/daily.npy")
plants = np.array([daily[:64].sum(axis=0),
                   daily[64:110].sum(axis=0),
                   daily[110:].sum(axis=0)])


def product(a, b):
    return sum(x * y for x, y in zip(a, b))


def cosine(a, b):
    norms = math.sqrt(product(a, a) * product(b, b))
    return product(a, b) / norms


# pure Python, as in volume 1
start = time.perf_counter()
lists = plants.tolist()
pure = [[cosine(a, b) for b in lists] for a in lists]
time_pure = time.perf_counter() - start

# NumPy: normalize the rows and multiply by the transpose
start = time.perf_counter()
norms = np.linalg.norm(plants, axis=1, keepdims=True)
unit = plants / norms
sim = unit @ unit.T
time_numpy = time.perf_counter() - start

print(sim.round(4))
print("equal to the 12th place:",
      np.allclose(pure, sim, rtol=0, atol=1e-12))
print(f"times: {time_pure * 1000:.2f} ms and "
      f"{time_numpy * 1000:.3f} ms")
