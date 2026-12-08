from run_cells import run

order = [1, 2, 3, 4, 5, 6]
one = run(order, seed=1)["credit"]
other = run(order, seed=2)["credit"]
different = one[one != other]
print(len(different), "members with different credit")
print(f"largest difference: ${abs(one - other).max():.2f}")
print(f"sum: ${one.sum():,.2f} and ${other.sum():,.2f}")
