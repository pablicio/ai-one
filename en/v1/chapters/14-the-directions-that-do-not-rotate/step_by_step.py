from distances import norm
from matrix import matrix_times_vector

A = [[2, 1], [1, 2]]
v = [1, 0]
for step in range(1, 9):
    w = matrix_times_vector(A, v)
    size = norm(w)
    v = [x / size for x in w]
    print(step, [round(x, 4) for x in v], round(size, 4))
