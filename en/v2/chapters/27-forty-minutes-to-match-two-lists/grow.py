import time

import pandas as pd

from match import by_dictionary, by_list
from trueup.cleaning import normalized_id

file = "data/raw/ged/usage/usage_2027-02.csv"
feb = pd.read_csv(file, dtype={"member_id": "string"})
feb["member_id"] = normalized_id(feb["member_id"])
everyone = list(feb["member_id"].unique())


def time_it(function, *arguments):
    start = time.perf_counter()
    result = function(*arguments)
    return result, time.perf_counter() - start


sizes, times = [], []
for n in [100, 200, 400, 800]:
    ids = everyone[:n]
    part = feb[feb["member_id"].isin(ids)]
    rows = list(zip(part["member_id"], part["kwh"]))
    a, t_list = time_it(by_list, ids, rows)
    b, t_dict = time_it(by_dictionary, ids, rows)
    assert a == b
    sizes.append((n, len(rows), n * len(rows)))
    times.append((n, t_list, t_dict))

print("members    rows  comparisons")
for n, rows, comparisons in sizes:
    print(f"{n:>10}  {rows:>6}  {comparisons:>11,}")
print("members    list (s)  dictionary (s)")
for n, t_list, t_dict in times:
    print(f"{n:>10}  {t_list:>9.3f}  {t_dict:>14.4f}")
