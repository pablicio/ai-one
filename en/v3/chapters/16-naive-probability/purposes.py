import pandas as pd


def labeled():
    """The 1,500 purposes classified by the officers."""
    r = pd.read_csv("data/raw/labeled_purposes.csv")
    loans = pd.read_csv("data/raw/loans.csv")
    return r.merge(loans[["application_id", "purpose"]],
                   on="application_id", validate="one_to_one")
