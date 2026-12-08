from run_cells import run

with_ = run([1, 2, 3, 4, 5, 6])["credit"].sum()
without = run([1, 2, 3, 5, 6])["credit"].sum()
print(f"without cell 4: ${without:,.2f}")
print(f"with cell 4:    ${with_:,.2f}")
print(f"the loss took:  ${without - with_:,.2f}")
