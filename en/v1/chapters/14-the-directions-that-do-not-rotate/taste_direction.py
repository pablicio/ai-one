import matplotlib.pyplot as plt

from matrix import multiply, transpose
from operations import mean, add, scale
from power import power_iteration
from similarity import dot_product

names = []
points = []
with open("cloud.csv", encoding="utf-8") as file:
    file.readline()
    for line in file:
        fields = line.strip().split(",")
        names.append(fields[0])
        points.append([float(fields[1]), float(fields[2])])

center = mean(points)
X = [add(p, scale(-1, center)) for p in points]  # centered
M = multiply(transpose(X), X)                    # 2 x 2
direction, eigenvalue = power_iteration(M)
print("center:", [round(c, 3) for c in center])
print("M:", [[round(x, 4) for x in row] for row in M])
print("dominant direction:", [round(d, 3) for d in direction])
print("eigenvalue:", round(eigenvalue, 4))

projections = [dot_product(x, direction) for x in X]
scores = sorted(zip(projections, names))
for value, name in scores:
    print(f"{name:13s} {value:+.3f}")

plt.figure(figsize=(5.5, 5.5))
plt.scatter([x[0] for x in X], [x[1] for x in X])
plt.plot([-0.5 * direction[0], 0.5 * direction[0]],
         [-0.5 * direction[1], 0.5 * direction[1]], linestyle="--")
plt.xlim(-0.5, 0.5)
plt.ylim(-0.5, 0.5)
plt.gca().set_aspect("equal")
plt.xlabel("energy (relative to the mean)")
plt.ylabel("acoustic (relative to the mean)")
plt.savefig("direcao_gosto.png", dpi=300, bbox_inches="tight")
