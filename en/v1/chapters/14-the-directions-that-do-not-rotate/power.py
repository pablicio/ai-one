from distances import norm
from matrix import matrix_times_vector


def power_iteration(M, steps=50):
    v = [1.0] + [0.0] * (len(M) - 1)
    for _ in range(steps):
        w = matrix_times_vector(M, v)
        size = norm(w)
        v = [x / size for x in w]
    return v, size
