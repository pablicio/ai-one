"""The rare target: stopping payment right in the first installments."""
from risk.data import seal, table, train_valid


def with_early(t):
    t = t.copy()
    days = (t["past_due_90_date"] - t["origination_date"]).dt.days
    # stopped on the 1st or 2nd installment: 90 days later, up to 150 days
    t["early"] = (days <= 150).astype(int)
    return t


def split():
    unlocked, _ = seal(with_early(table()))
    return train_valid(unlocked)
