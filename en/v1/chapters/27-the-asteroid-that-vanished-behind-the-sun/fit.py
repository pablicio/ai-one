import matplotlib.pyplot as plt

from least_squares import descent, loss, closed_form
from sold import grades_and_prices

pairs = grades_and_prices(2026, 200)
a_d, b_d, history = descent(pairs, 0.01, 5000)
a_f, b_f = closed_form(pairs)
for name, a, b in [("descent", a_d, b_d),
                   ("closed", a_f, b_f),
                   ("Beto's", 15, -30)]:
    print(f"{name:8} a = {a:7.3f}  b = {b:7.3f}  "
          f"loss {loss(pairs, a, b):6.2f}")

plt.figure(figsize=(6, 3.5))
plt.plot(range(1, 5001), history)
plt.yscale("log")
plt.xlabel("descent step")
plt.ylabel("loss ($²)")
plt.savefig("perda.png", dpi=300, bbox_inches="tight")

plt.figure(figsize=(6, 3.5))
plt.scatter([x for x, _ in pairs], [y for _, y in pairs],
            s=8, color="0.5")
ns = [3, 10]
plt.plot(ns, [a_f * x + b_f for x in ns],
         label="least squares")
plt.plot(ns, [15 * x - 30 for x in ns], "--",
         label="Beto's rule")
plt.xlabel("condition grade")
plt.ylabel("sale price ($)")
plt.legend()
plt.savefig("reta_ajustada.png", dpi=300, bbox_inches="tight")
