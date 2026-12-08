import pandas as pd

from jussara_rule import portfolio, jussara_rules

t = portfolio()
t = t[t["origination_date"].dt.year == 2025]
table = pd.DataFrame({
    "agent": t["agent"],
    "by the rule": jussara_rules(t).all(axis=1),
    "reached 90": t["past_due_90_date"].notna()})
summary = table.groupby("agent").mean()
summary = summary.sort_values("by the rule")
print((summary * 100).round(1).to_string())
