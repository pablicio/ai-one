from sklearn.ensemble import IsolationForest

from recent import COLUMNS, recent

r = recent()
forest = IsolationForest(n_estimators=500, random_state=0)
forest.fit(r[COLUMNS])
# score_samples: the smaller, the easier to isolate
r["score"] = -forest.score_samples(r[COLUMNS])

short = {"amount": "amount", "installments": "inst",
         "declared_revenue": "revenue",
         "age": "age", "business_age_months": "business",
         "channel": "channel", "score": "score"}
queue = r.sort_values("score", ascending=False)
print(f"{len(r):,} applications; the ten strangest:")
print(queue[list(short)].rename(columns=short).head(10)
      .round(3).to_string(index=False))
