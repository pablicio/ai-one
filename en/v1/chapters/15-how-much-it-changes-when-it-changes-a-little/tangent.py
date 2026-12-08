import matplotlib.pyplot as plt

from demand import demand

p0, p1 = 89.90, 99.90
average = (demand(p1) - demand(p0)) / (p1 - p0)
h = 0.001
instantaneous = (demand(p0 + h) - demand(p0 - h)) / (2 * h)


def line(p, slope):
    # the line through (p0, demand(p0)) with that slope
    return demand(p0) + slope * (p - p0)


prices = [40 + i for i in range(101)]
xs = [p0 - 30, p0 + 40]
plt.figure(figsize=(6, 3.8))
plt.plot(prices, [demand(p) for p in prices], label="demand")
plt.plot(xs, [line(x, average) for x in xs], linestyle=":",
         label="secant (average rate)")
plt.plot(xs, [line(x, instantaneous) for x in xs],
         linestyle="--", label="tangent (derivative)")
plt.scatter([p0, p1], [demand(p0), demand(p1)])
plt.xlabel("reissue price ($)")
plt.ylabel("copies per month")
plt.legend()
plt.savefig("tangente.png", dpi=300, bbox_inches="tight")
print(f"average rate from ${p0} to ${p1}: {average:.3f}"
      " copies per dollar")
print(f"derivative at ${p0}: {instantaneous:.3f}"
      " copies per dollar")
