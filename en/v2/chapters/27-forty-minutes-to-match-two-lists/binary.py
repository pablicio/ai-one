import bisect

import pandas as pd

from match import by_dictionary
from trueup.cleaning import normalized_id


def by_binary_search(ids, rows):
    ordered = sorted(rows, key=lambda row: row[0])
    keys = [member_id for member_id, _ in ordered]
    totals = []
    for member_id in ids:
        start = bisect.bisect_left(keys, member_id)
        end = bisect.bisect_right(keys, member_id)
        total = 0.0
        for _, kwh in ordered[start:end]:
            total += kwh
        totals.append(total)
    return totals


file = "data/raw/ged/usage/usage_2027-02.csv"
feb = pd.read_csv(file, dtype={"member_id": "string"})
feb["member_id"] = normalized_id(feb["member_id"])
ids = list(feb["member_id"].unique())
rows = list(zip(feb["member_id"], feb["kwh"]))
binary = by_binary_search(ids, rows)
dictionary = by_dictionary(ids, rows)
print("same totals:", binary == dictionary)
