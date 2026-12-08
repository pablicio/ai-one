from policies import policies

test, values, rules = policies()
start = test["origination_date"].min()
end = test["origination_date"].max()
print(f"test: {len(test):,} loans, {start:%m/%d/%Y}"
      f" to {end:%m/%d/%Y}\n")
print("policy                   approves default       profit")
for name, approve in rules.items():
    default = test["target"].to_numpy()[approve].mean()
    print(f"{name:24} {approve.mean():6.1%} {default:9.2%}"
          f" {values[approve].sum():10,.0f}")
