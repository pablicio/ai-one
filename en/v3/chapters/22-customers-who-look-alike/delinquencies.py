"""The loans that reached 30 days past due."""
import pandas as pd

from risk.target import EXTRACT, portfolio
from risk.data import with_features

PROFILE = ["amount", "installments", "declared_revenue",
           "burden", "age", "business_age_months",
           "customer_since_months", "previous_loans",
           "previous_delinquencies", "delinquency_installment"]


def late_ones():
    """Those that reached 30 days in time to know the ending."""
    t = with_features(portfolio())
    cutoff = EXTRACT - pd.Timedelta(days=60)
    t = t[t["past_due_30_date"] <= cutoff].copy()
    days = (t["past_due_30_date"] - t["origination_date"]).dt.days
    # the installment that stopped being paid: 30 days before the mark
    t["delinquency_installment"] = (days - 30) // 30
    t["reached_90"] = t["past_due_90_date"].notna()
    return t
