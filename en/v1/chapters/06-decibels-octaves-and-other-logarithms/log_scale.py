import math

import matplotlib.pyplot as plt

v0 = 2400.0
rate = (9000 / 2400) ** (1 / 7) - 1

years = list(range(0, 21))
values = []
logs = []
for t in years:
    v = v0 * (1 + rate) ** t
    values.append(v)
    logs.append(math.log10(v))

for t in [0, 1, 2, 10, 20]:
    print(f"year {t:2d}  value {values[t]:10.2f}"
          f"  log10 {logs[t]:.4f}")
print(f"each year adds {math.log10(1 + rate):.4f} to log10")

plt.figure(figsize=(6, 5))
plt.subplot(2, 1, 1)
plt.plot(years, values)
plt.ylabel("value ($)")
plt.subplot(2, 1, 2)
plt.plot(years, values)
plt.yscale("log")
plt.ylabel("value ($), log scale")
plt.xlabel("years since 2019")
plt.savefig("escala_log.png", dpi=300, bbox_inches="tight")
