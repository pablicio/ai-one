import matplotlib.pyplot as plt

first_week = 80  # copies in the week of release
half_life = 3    # weeks until sales fall to half

weeks = list(range(0, 52))
sales = []
for s in weeks:
    sales.append(first_week * 0.5 ** (s / half_life))

for s in [0, 3, 6, 9, 12]:
    print(f"week {s:2d}: {sales[s]:5.1f} copies")
print(f"total in 52 weeks: {sum(sales):.0f} copies")

plt.figure(figsize=(6, 3.5))
plt.plot(weeks, sales, marker="o", markersize=3)
plt.xlabel("weeks since release")
plt.ylabel("copies sold in the week")
plt.savefig("reedicao.png", dpi=300, bbox_inches="tight")
