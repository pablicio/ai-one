from experiment import metrics, build_table

table = build_table()
for points in range(25, 31):
    m = metrics(table, points / 100)
    print(f"{points}%: idle $ {m['idle_credit']:>9,.0f},"
          f" lose {m['lose_more_than_10pct']}")
