from demand import demand


def profit(price):
    return (price - 45.00) * demand(price)


prices = [40 + 0.1 * k for k in range(1101)]
profits = [profit(p) for p in prices]
max_profit, max_price = max(zip(profits, prices))
print(f"$ {max_price:.2f}, profit of $ {max_profit:.2f}")
