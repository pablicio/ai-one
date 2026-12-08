import matplotlib.pyplot as plt

from integral import riemann, trapezoid
from promo import sales_per_hour

print("    n    rectangles     trapezoids")
for n in [1, 4, 10, 20, 100, 1000]:
    r = riemann(sales_per_hour, 0, 20, n)
    t = trapezoid(sales_per_hour, 0, 20, n)
    print(f"{n:5d}  {r:12.2f}  {t:12.2f}")

ts = [i / 10 for i in range(201)]
plt.figure(figsize=(6, 3.6))
plt.bar([2 * i for i in range(10)],
        [sales_per_hour(2 * i) for i in range(10)],
        width=2, align="edge", color="0.85", edgecolor="0.4")
plt.plot(ts, [sales_per_hour(t) for t in ts])
plt.xlabel("hours since the start of the promotion")
plt.ylabel("sales ($ per hour)")
plt.savefig("retangulos.png", dpi=300, bbox_inches="tight")
