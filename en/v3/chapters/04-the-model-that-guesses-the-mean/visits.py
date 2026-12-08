import pandas as pd

NUMBERS = ["age", "business_age_months",
           "customer_since_months", "previous_loans",
           "previous_delinquencies", "amount", "installments"]


def visits():
    """The officers' visits, with the application data."""
    v = pd.read_csv("data/raw/visits.csv")
    loans = pd.read_csv("data/raw/loans.csv")
    return v.merge(loans, on="application_id", validate="one_to_one")
