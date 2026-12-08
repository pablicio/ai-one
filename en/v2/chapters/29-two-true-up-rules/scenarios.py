from experiment import INPUTS, metrics, build_table
from trueup import record

table = build_table()
print("usage    idle credit  changes hands  lose >10%")
for p in [0, 0.25, 0.5, 0.75, 1]:
    m = metrics(table, p)
    record.record("mixed rule", {"p_usage": p}, m,
                       INPUTS)
    print(f"{p:>7.0%}  {m['idle_credit']:>14,.0f}"
          f"  {m['changes_hands']:>11,.0f}"
          f"  {m['lose_more_than_10pct']:>11}")
