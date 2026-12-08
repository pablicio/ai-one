customers = 21_000
records = 38_000
cells = customers * records
purchases = 120_000
parameters = 1_200_000_000            # the number on slide 11
print(f"matrix cells: {cells:,}")
print(f"purchases (ones): {purchases:,}")
print(f"filled fraction: {purchases / cells:.5%}")
print(f"parameters per purchase: {parameters / purchases:,.0f}")
