from matrix import matrix_times_vector, multiply, transpose
from operations import mean, add, scale
from power import power_iteration

points = []
with open("cloud.csv", encoding="utf-8") as file:
    file.readline()
    for line in file:
        fields = line.strip().split(",")
        points.append([float(fields[1]), float(fields[2])])

center = mean(points)
X = [add(p, scale(-1, center)) for p in points]
M = multiply(transpose(X), X)
d, lam = power_iteration(M)
other = [-d[1], d[0]]  # perpendicular to the first
Mv = matrix_times_vector(M, other)
print("second direction:", [round(x, 3) for x in other])
print("M v / v:", [round(a / b, 4) for a, b in zip(Mv, other)])
print("eigenvalues:", round(lam, 4),
      round(Mv[0] / other[0], 4))
