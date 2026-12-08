import matplotlib.pyplot as plt

from line import fair_price

# condition grade (1 to 10) and price marked on the tag, in dollars
grades = [4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10]
prices = [32, 45, 49, 58, 64, 89, 74, 70, 92, 104, 101, 118]

print("grade     tag   line   deviation")
for grade, price in zip(grades, prices):
    line = fair_price(grade)
    deviation = price - line
    alert = "  <-- check" if abs(deviation) > 10 else ""
    print(f"{grade:4d}{price:10d}{line:7.1f}"
          f"{deviation:+8.1f}{alert}")

plt.figure(figsize=(6, 3.5))
plt.scatter(grades, prices)
plt.plot([3.5, 10.5], [fair_price(3.5), fair_price(10.5)])
plt.xlabel("condition grade")
plt.ylabel("price on the tag ($)")
plt.savefig("reta_preco.png", dpi=300, bbox_inches="tight")
