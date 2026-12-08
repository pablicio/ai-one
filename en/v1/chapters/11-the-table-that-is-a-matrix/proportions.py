from customers import read_customers
from matrix import matrix_times_vector
from operations import scale

names, C = read_customers("customers.csv")
P = []
for row in C:
    P.append(scale(1 / sum(row), row))
affinity = matrix_times_vector(P, [0.7, 0, 0, 0, 0.3, 0])
for value, name in sorted(zip(affinity, names), reverse=True):
    print(f"{name:13s} {value:.3f}")
