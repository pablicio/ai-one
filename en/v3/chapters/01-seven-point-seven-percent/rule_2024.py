from jussara_rule import portfolio, jussara_rules

t = portfolio()
t = t[t["origination_date"].dt.year == 2024]
approve = jussara_rules(t).all(axis=1)
ninety = t["past_due_90_date"].notna()
print(f"the rule would approve {approve.mean():.0%} of {len(t):,}")
print(f"90 days, approved: {ninety[approve].mean():.1%}")
print(f"90 days, refused:  {ninety[~approve].mean():.1%}")
