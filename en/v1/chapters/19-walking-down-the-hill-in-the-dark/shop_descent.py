import matplotlib.pyplot as plt

from two_levers import gradient, profit


def loss(price, hundreds):
    # the opposite of profit, in hundreds of $: smaller is better
    return -profit(price, 100 * hundreds) / 100


eta = 1.0
p, c = 89.90, 0.0  # today's price, no ads
path = [(p, c)]
for step in range(1, 101):
    gp, gc = gradient(loss, p, c)
    p, c = p - eta * gp, c - eta * gc
    path.append((p, c))
    if step in [1, 2, 5, 20, 100]:
        ad, profit_now = 100 * c, -100 * loss(p, c)
        print(f"step {step:3d}: $ {p:6.2f},"
              f" ads $ {ad:6.1f},"
              f" profit $ {profit_now:8.2f}")

prices = [80 + 0.25 * i for i in range(61)]
hundreds = [0.25 * j for j in range(41)]
Z = [[loss(x, y) for x in prices] for y in hundreds]
plt.figure(figsize=(7, 4.2))
plt.contour(prices, hundreds, Z, levels=15, colors="0.6",
            linestyles="solid")
plt.plot([q[0] for q in path], [q[1] for q in path],
         marker="o", markersize=2)
plt.gca().set_aspect("equal")
plt.xlabel("reissue price ($)")
plt.ylabel("ads (hundreds of $)")
plt.savefig("descida_loja.png", dpi=300, bbox_inches="tight")
