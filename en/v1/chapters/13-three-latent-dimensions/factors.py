import math

from customers import read_customers
from matrix import multiply, transpose

names, R = read_customers("ratings.csv")

# two numbers per record: for dancing and for sitting still
# frevo, forró, rock, choro, bossa, jazz
records = [[1.0, 0.1], [0.9, 0.3], [0.8, 0.0],
           [0.2, 1.0], [0.1, 0.9], [0.0, 1.0]]
# two numbers per customer: how much they like each kind, 0 to 5
tastes = [[4, 3], [4, 4], [5, 0], [1, 5],
          [2, 2], [4, 1], [0, 4], [3, 5]]


def mean_error(A, B):
    total = 0
    n = 0
    for row_a, row_b in zip(A, B):
        for a, b in zip(row_a, row_b):
            total += (a - b) ** 2
            n += 1
    return math.sqrt(total / n)


R_hat = multiply(tastes, transpose(records))
print("Marina, real rating:    ", R[3])
print("Marina, reconstructed:  ",
      [round(x, 1) for x in R_hat[3]])
print(f"mean error with 2 factors: {mean_error(R, R_hat):.2f}")

dance_only_tastes = [[g[0]] for g in tastes]
dance_only_records = [[d[0]] for d in records]
R_one = multiply(dance_only_tastes,
                 transpose(dance_only_records))
print("Marina, dance only:     ", [round(x, 1) for x in R_one[3]])
print(f"mean error with 1 factor:  {mean_error(R, R_one):.2f}")
