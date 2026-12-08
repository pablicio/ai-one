from customers import read_customers
from factors import mean_error
from matrix import multiply, transpose

names, R = read_customers("ratings.csv")
means = [[sum(row) / len(row)] for row in R]
ones = [[1] for _ in range(6)]
R_mean = multiply(means, transpose(ones))
e = mean_error(R, R_mean)
print(f"mean error, only each customer's mean: {e:.2f}")
