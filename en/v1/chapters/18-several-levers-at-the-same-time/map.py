import math

import matplotlib.pyplot as plt

from two_levers import gradient, profit


def profit_c(price, hundreds):
    # the same profit, with the ads measured in hundreds of dollars
    return profit(price, 100 * hundreds)


prices = [70 + 0.5 * i for i in range(81)]  # $70 to $110
hundreds = [0.25 * j for j in range(81)]    # $0 to $2,000
Z = [[profit_c(p, c) for p in prices] for c in hundreds]

plt.figure(figsize=(7, 4))
lines = plt.contour(prices, hundreds, Z, levels=12,
                     colors="0.4")
plt.clabel(lines, fontsize=7, fmt="%.0f")

xs, ys, us, vs = [], [], [], []
for p in range(72, 110, 6):
    for c in range(1, 20, 3):
        gx, gy = gradient(profit_c, p, c)
        size = math.sqrt(gx ** 2 + gy ** 2)
        xs.append(p)
        ys.append(c)
        us.append(gx / size)
        vs.append(gy / size)
plt.quiver(xs, ys, us, vs, angles="xy", scale_units="xy",
           scale=0.6, width=0.004)
plt.scatter([88], [7.457], marker="*", s=150)
plt.gca().set_aspect("equal")
plt.xlabel("reissue price ($)")
plt.ylabel("ads (hundreds of $ per month)")
plt.savefig("mapa_lucro.png", dpi=300, bbox_inches="tight")
print("profit at the peak:", round(profit(88, 745.7), 2))
