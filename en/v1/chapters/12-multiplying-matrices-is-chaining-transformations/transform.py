import matplotlib.pyplot as plt

from house import HOUSE
from matrix import matrix_times_vector, multiply

R = [[0, -1], [1, 0]]        # rotate 90 degrees counterclockwise
S = [[2, 0], [0, 1]]         # stretch 2 times horizontally
I = [[1, 0], [0, 1]]         # the identity: changes nothing

SR = multiply(S, R)          # first R, then S
RS = multiply(R, S)          # first S, then R
print("S R =", SR)
print("R S =", RS)

plt.figure(figsize=(9, 3.4))
for position, M, title in [(1, I, "original"),
                           (2, SR, "rotate, then stretch"),
                           (3, RS, "stretch, then rotate")]:
    plt.subplot(1, 3, position)
    xs = []
    ys = []
    for point in HOUSE:
        x, y = matrix_times_vector(M, point)
        xs.append(x)
        ys.append(y)
    plt.plot(xs, ys, marker="o", markersize=3)
    plt.xlim(-3.5, 3.5)
    plt.ylim(-3.5, 3.5)
    plt.gca().set_aspect("equal")
    plt.title(title)
plt.savefig("transformacoes.png", dpi=300, bbox_inches="tight")
