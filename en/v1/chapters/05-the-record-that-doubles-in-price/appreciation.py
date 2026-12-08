import matplotlib.pyplot as plt

v0 = 2400.0   # what the shop paid in 2019
v7 = 9000.0   # what it is worth in 2026, seven years later
years = 7

step = (v7 - v0) / years              # linear: add
rate = (v7 / v0) ** (1 / years) - 1   # exponential: multiply
print(f"linear: + ${step:.2f} per year")
print(f"exponential: {rate * 100:.2f}% a year")
print()
print("year    linear  exponential")
for t in range(years + 1):
    linear = v0 + step * t
    exponential = v0 * (1 + rate) ** t
    print(f"{2019 + t}  {linear:8.2f}  {exponential:11.2f}")

ts = []
for i in range(0, 71):
    ts.append(i / 10)
linears = []
exponentials = []
for t in ts:
    linears.append(v0 + step * t)
    exponentials.append(v0 * (1 + rate) ** t)

plt.figure(figsize=(6, 3.5))
plt.plot(ts, linears, linestyle="--", label="linear")
plt.plot(ts, exponentials, label="exponential")
plt.scatter([0, 7], [v0, v7])
plt.xlabel("years since 2019")
plt.ylabel("record value ($)")
plt.legend()
plt.savefig("valorizacao.png", dpi=300, bbox_inches="tight")
