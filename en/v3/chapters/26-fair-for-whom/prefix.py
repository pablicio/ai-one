from regions import with_region

t = with_region()
land = t[t["prefix"] > 0]
print(f"landline: {len(land) / len(t):.0%} of applications")
regions = land.groupby("prefix")["region"].nunique()
print(f"landline prefixes: {len(regions)};"
      f" with a single region: {(regions == 1).sum()}")
print(land.groupby("region")["prefix"].unique().to_string())
