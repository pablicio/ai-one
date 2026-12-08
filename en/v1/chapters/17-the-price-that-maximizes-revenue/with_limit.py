from demand import demand


def limited_profit(price):
    sold = min(demand(price), 100)
    return (price - 38.00) * sold


prices = [40 + 0.1 * k for k in range(1101)]
profits = [limited_profit(p) for p in prices]
max_profit, max_price = max(zip(profits, prices))
print(f"$ {max_price:.2f}, profit of $ {max_profit:.2f}")
print(f"demand at that price: {demand(max_price):.1f} copies")
