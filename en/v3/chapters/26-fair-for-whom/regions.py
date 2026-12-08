"""The model's table with the region and the phone prefix."""
import numpy as np
import pandas as pd

from risk.data import seal, table, train_valid
from risk.purpose import with_debt


def with_region():
    customers = pd.read_csv("data/raw/customers.csv")
    t = with_debt(table()).merge(
        customers[["customer_id", "region"]], on="customer_id")
    phone = t["reference_phone"].str.replace(r"\D", "",
                                             regex=True)
    number = phone.str[2:]
    # landline: the first four digits; cell: 0
    t["prefix"] = np.where(number.str.len() == 8,
                           number.str[:4], "0").astype(int)
    return t


def split():
    """Training and validation, without touching the sealed test."""
    unlocked, _ = seal(with_region())
    return train_valid(unlocked)
