from trueup.calculation import RATE
from trueup.reconciliation import reconcile

r = reconcile("2027-02")
missing = r["missing"]
affected = int((missing > 0).sum())
largest = r["side"].loc[missing.idxmax(), "name"]
print(f"members short of credit: {affected:,}")
print(f"credit that was missing: $ {missing.sum():,.2f}"
      f" ({r['missing_kwh']:,.2f} kWh)")
print(f"largest loss: {largest}, $ {missing.max():,.2f}")
by_plant = missing.groupby(r["side"]["plant"]).sum()
print(by_plant.map("$ {:,.2f}".format).to_string())
print(f"headquarters row at GED: $ {r['hq_dollars']:,.2f}"
      f" ({r['hq_kwh']:,.2f} kWh)")

difference = missing.sum() - r["hq_dollars"]
one_by_one = missing.sum() - r["missing_kwh"] * RATE
leftover = r["leftover_kwh"] * RATE
print(f"difference: $ {difference:.2f}")
print(f"  rounding of the dollars, one by one: $ {one_by_one:.2f}")
print(f"  leftover of the month's kWh: {r['leftover_kwh']:.3f} kWh,"
      f" $ {leftover:.2f}")
