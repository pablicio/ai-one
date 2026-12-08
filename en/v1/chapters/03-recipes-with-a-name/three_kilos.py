from shipping import shipping, package_weight

for n in range(10, 16):
    p = package_weight(n)
    print(n, p, shipping(p))
