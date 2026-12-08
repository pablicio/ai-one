from two_levers import gradient, profit


def loss(price, hundreds):
    return -profit(price, 100 * hundreds) / 100


p, c = 89.90, 0.0
for step in range(1, 101):
    gp, gc = gradient(loss, p, c)
    p, c = p - 4 * gp, c - 4 * gc
    if step in [1, 2, 5, 20, 100]:
        print(f"step {step:3d}: $ {p:6.2f},"
              f" ads $ {100 * c:6.1f}")
