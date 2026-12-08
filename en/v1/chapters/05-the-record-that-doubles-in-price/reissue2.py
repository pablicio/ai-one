sales = []
for s in range(26):
    sales.append(120 * 0.5 ** (s / 2))
print(f"total: {sum(sales):.0f} copies")
print(f"week 25: {sales[25]:.2f} copies")
