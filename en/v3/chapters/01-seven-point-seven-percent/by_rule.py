from jussara_rule import portfolio, jussara_rules

t = portfolio()
t = t[t["origination_date"].dt.year == 2025]
rules = jussara_rules(t)
ninety = t["past_due_90_date"].notna()
print("rule                            refuses  reached 90")
for name in rules.columns:
    refuse = ~rules[name]
    if refuse.any():
        rate = ninety[refuse].mean()
        print(f"{name:32} {refuse.sum():6,} {rate:14.1%}")
