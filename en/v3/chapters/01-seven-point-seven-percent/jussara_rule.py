import pandas as pd

RATE = 0.045           # interest per month
DEBT = ("debt|loan.?shark|credit.?card|payday|overdraft|"
        "behind|past.?due|owe|collect")


def portfolio():
    """The loans with what collections knows about each one."""
    loans = pd.read_csv("data/raw/loans.csv",
                        parse_dates=["origination_date"])
    col = pd.read_csv("data/raw/collections.csv")
    return loans.merge(col, on="application_id")


def jussara_rules(t):
    """The twelve rules: one column per rule, True if it passes."""
    n = t["installments"]
    installment = t["amount"] * RATE / (1 - (1 + RATE) ** -n)
    rev = t["declared_revenue"]
    new = t["previous_loans"] == 0
    online = t["channel"] == "online"
    festival = t["business_type"] == "festival vendor"
    text = t["purpose"].str.lower()
    return pd.DataFrame({
        "age 21 or older": t["age"] >= 21,
        "age 70 or younger": t["age"] <= 70,
        "business 6 months or older":
            t["business_age_months"] >= 6,
        "revenue of $800 or more": rev >= 800,
        "amount up to 1.5 times revenue": t["amount"] <= 1.5 * rev,
        "installment up to 30% of revenue":
            installment <= 0.30 * rev,
        "no previous delinquency": t["previous_delinquencies"] == 0,
        "new: up to $3,000": ~new | (t["amount"] <= 3000),
        "new: up to 15 installments": ~new | (n <= 15),
        "new: served in person": ~new | ~online,
        "purpose is not debt": ~text.str.contains(DEBT),
        "festival: up to $1,500": ~festival | (t["amount"] <= 1500),
    })


if __name__ == "__main__":
    t = portfolio()
    t = t[t["origination_date"].dt.year == 2025]
    rules = jussara_rules(t)
    print("rule                            would refuse")
    for name in rules.columns:
        print(f"{name:32} {(~rules[name]).sum():9,}")

    approve = rules.all(axis=1)
    ninety = t["past_due_90_date"].notna()
    everyone = ninety.mean()
    approved = ninety[approve].mean()
    refused = ninety[~approve].mean()
    print()
    print(f"2025 loans:           {len(t):,}")
    print(f"the rule would approve: {approve.sum():,}"
          f" ({approve.mean():.0%})")
    print(f"reached 90 days:      {everyone:.1%} of all")
    print(f"  among the approved: {approved:.1%}")
    print(f"  among the refused:  {refused:.1%}")
