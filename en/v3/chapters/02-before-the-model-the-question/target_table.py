from risk.target import portfolio, with_target, mature

t = portfolio()
m = mature(t)
lag = (m["past_due_90_date"] - m["origination_date"]).dt.days
definitions = {
    "30 days, ever": m["past_due_30_date"].notna(),
    "90 days, ever": m["past_due_90_date"].notna(),
    "90 days within 12 months": lag <= 365,
}
print(f"loans in the extract:    {len(t):,}")
print(f"mature (through 3/12/2026): {len(m):,}")
print()
for name, positive in definitions.items():
    n, rate = positive.sum(), positive.mean()
    print(f"{name:24} {n:6,}  {rate:6.1%}")

train = with_target(t)
print()
print(f"training table: {len(train):,} rows,"
      f" {train['target'].sum():,} positives")
