"""The 2027 applications, still with no payment history."""
from risk.target import portfolio
from risk.data import with_features

COLUMNS = ["amount", "installments", "declared_revenue",
           "burden", "age", "business_age_months",
           "customer_since_months", "previous_loans",
           "online"]


def recent():
    t = with_features(portfolio())
    # how many different customers gave the same phone
    by_phone = t.groupby("reference_phone")["customer_id"]
    t["same_phone"] = t["reference_phone"].map(
        by_phone.nunique())
    t["online"] = (t["channel"] == "online").astype(int)
    return t[t["origination_date"] >= "2027-01-01"].copy()
