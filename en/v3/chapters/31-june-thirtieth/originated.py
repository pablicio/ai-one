"""What was in fact lent through June 11."""
import pandas as pd

from in_production import model, scores, applications

DEPLOY = pd.Timestamp("2027-05-17")
CUTOFF = 0.13                  # the one from the meeting with the bank


def originated(with_model=True):
    """The whole extract, plus those approved in production."""
    loans = pd.read_csv("data/raw/loans.csv",
                        parse_dates=["origination_date"])
    p = applications()
    approve = pd.Series(True, index=p.index)
    if with_model:
        score = scores(model(), p)
        fest = p["business_type"] == "festival vendor"
        rule_12 = ~(fest & (p["amount"] > 1500))
        decide = (score < CUTOFF) & rule_12
        approve = (p["origination_date"] < DEPLOY) | decide
    columns = ["application_id", "origination_date", "amount"]
    return pd.concat([loans[columns], p.loc[approve, columns]])


def covenant(collections):
    """Balance more than 90 days past due / total balance."""
    active = collections[collections["status"].isin(["current",
                                                     "late"])]
    bad = active["current_days_past_due"] > 90
    return (active.loc[bad, "outstanding_balance"].sum()
            / active["outstanding_balance"].sum())
