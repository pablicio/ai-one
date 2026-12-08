from sklearn.cluster import KMeans

from delinquencies import PROFILE, late_ones

t = late_ones()
km = KMeans(4, n_init=10, random_state=0).fit(t[PROFILE])
t["group"] = km.labels_
short = {"amount": "amount",
         "declared_revenue": "revenue",
         "age": "age", "previous_delinquencies": "late",
         "reached_90": "reached_90"}
means = t.groupby("group")[list(short)].mean().round(2)
print(means.rename(columns=short).to_string())
