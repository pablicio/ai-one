from customers import read_customers
from matrix import shape, matrix_times_vector

names, C = read_customers("customers.csv")
print("shape of C:", shape(C))

# the reissue: 70% frevo, 30% forró, in the six styles of the table
g = [0.7, 0, 0, 0, 0.3, 0]
affinity = matrix_times_vector(C, g)

pairs = sorted(zip(affinity, names), reverse=True)
for value, name in pairs:
    print(f"{name:13s} {value:5.1f}")
