from shipping import shipping, package_weight

for n in range(1, 11):
    p = package_weight(n)
    print(f"{n:2d} records  {p:5d} g  ${shipping(p):6.2f}")
