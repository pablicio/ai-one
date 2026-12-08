"""The target: reaching 90 days past due within 12 months."""
import pandas as pd

EXTRACT = pd.Timestamp("2027-03-12")   # the day of the extract
WINDOW = 365                           # days after origination

# what is known on the origination day
APPLICATION = ["product", "amount", "installments", "purpose",
               "business_type", "channel", "age",
               "business_age_months", "customer_since_months",
               "previous_loans", "previous_delinquencies",
               "declared_revenue", "reference_phone",
               "agent"]
DATES = ["past_due_30_date", "past_due_60_date", "past_due_90_date",
         "payoff_date", "writeoff_date"]


def portfolio():
    """The loans with what collections knows about each one."""
    loans = pd.read_csv("data/raw/loans.csv",
                        parse_dates=["origination_date"])
    col = pd.read_csv("data/raw/collections.csv",
                      parse_dates=DATES)
    return loans.merge(col, on="application_id",
                       validate="one_to_one")


def mature(t):
    """The loans with the whole window already observed."""
    cutoff = EXTRACT - pd.Timedelta(days=WINDOW)
    return t[t["origination_date"] <= cutoff].copy()


def with_target(t):
    """The mature ones, with the target column: 1 if they reached 90 days."""
    t = mature(t)
    lag = (t["past_due_90_date"] - t["origination_date"]).dt.days
    t["target"] = (lag <= WINDOW).astype(int)
    return t
