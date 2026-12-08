from policies import policies

test, values, rules = policies()
target = test["target"].to_numpy()
for product in ["Working capital", "Sole Prop Plus"]:
    s = (test["product"] == product).to_numpy()
    print(f"{product} ({s.sum():,} loans)")
    for name, approve in rules.items():
        a = s & approve
        profit = values[a].sum()
        print(f"  {name:24} {a.sum() / s.sum():6.1%}"
              f" {target[a].mean():7.2%} {profit:9,.0f}")
