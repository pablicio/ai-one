from risk.target import portfolio

t = portfolio()
vintage = t["origination_date"].dt.to_period("Q")
ninety = t["past_due_90_date"].notna()
rate = ninety.groupby(vintage).mean()
print("vintage  reached 90 days through 3/12/2027")
for quarter, value in rate.loc["2025Q1":].items():
    print(f"{quarter}   {value:6.1%}")
