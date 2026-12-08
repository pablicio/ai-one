from customers import read_customers
from matrix import matrix_times_vector

names, C = read_customers("customers.csv")
affinity = matrix_times_vector(C, [0, 0.2, 0.8, 0, 0, 0])
for value, name in sorted(zip(affinity, names), reverse=True):
    print(f"{name:13s} {value:5.1f}")
