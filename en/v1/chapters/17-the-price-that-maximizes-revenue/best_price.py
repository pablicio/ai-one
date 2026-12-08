import matplotlib.pyplot as plt

from profit import profit, revenue

prices = [40 + 0.1 * k for k in range(1101)]  # $40 to $150
profits = [profit(p) for p in prices]
max_profit, max_price = max(zip(profits, prices))
print(f"by search: $ {max_price:.2f},"
      f" profit of $ {max_profit:.2f}")
for p in [69.90, 88.00, 89.90, 99.90]:
    print(f"  at $ {p:6.2f}:"
          f" profit of $ {profit(p):7.2f} per month")

plt.figure(figsize=(6, 3.6))
plt.plot(prices, [revenue(p) for p in prices], linestyle="--",
         label="revenue")
plt.plot(prices, profits, label="profit")
plt.scatter([max_price], [max_profit])
plt.xlabel("reissue price ($)")
plt.ylabel("$ per month")
plt.legend()
plt.savefig("lucro.png", dpi=300, bbox_inches="tight")
