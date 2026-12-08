"""Points in the plane: inside the circle is +1, outside is −1."""
import random


def points(n=100, seed=0):
    r = random.Random(seed)
    xs, ys = [], []
    for _ in range(n):
        x = [r.uniform(-1, 1), r.uniform(-1, 1)]
        inside = x[0] ** 2 + x[1] ** 2 < 0.5
        xs.append(x)
        ys.append(1.0 if inside else -1.0)
    return xs, ys
