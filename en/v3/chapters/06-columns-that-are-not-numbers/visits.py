import pandas as pd

NUMBERS = ["age", "business_age_months",
           "customer_since_months", "previous_loans",
           "previous_delinquencies", "amount", "installments"]


def visits():
    """The officers' visits, with the application and the region."""
    v = pd.read_csv("data/raw/visits.csv")
    loans = pd.read_csv("data/raw/loans.csv")
    c = pd.read_csv("data/raw/customers.csv")
    t = v.merge(loans, on="application_id", validate="one_to_one")
    region = c[["customer_id", "region"]]
    return t.merge(region, on="customer_id",
                   validate="many_to_one")
