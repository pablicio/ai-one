from sklearn.ensemble import IsolationForest

from recent import COLUMNS, recent

r = recent()
columns = COLUMNS + ["same_phone"]
forest = IsolationForest(n_estimators=500, random_state=0)
forest.fit(r[columns])
r["score"] = -forest.score_samples(r[columns])

queue = r.sort_values("score", ascending=False).head(20)
short = {"origination_date": "date", "amount": "amount",
         "installments": "inst", "agent": "agent",
         "reference_phone": "phone",
         "same_phone": "same", "score": "score"}
queue = queue[list(short)].rename(columns=short)
queue["date"] = queue["date"].dt.strftime("%m/%d")
print(queue.round(3).to_string(index=False))
