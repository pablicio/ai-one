from shipping import shipping


def compact_weight(n):
    return 150 + 70 * n


for n in range(1, 6):
    p = compact_weight(n)
    print(f"{n} seven-inches  {p:4d} g  ${shipping(p):5.2f}")
