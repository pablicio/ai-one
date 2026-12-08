from sklearn.ensemble import IsolationForest

from recent import COLUMNS, recent

r = recent()
forest = IsolationForest(n_estimators=500, random_state=0)
forest.fit(r[COLUMNS])
score = -forest.score_samples(r[COLUMNS])
position = (-score).argsort().argsort() + 1
phone = r["reference_phone"]
scam = (phone == "(71) 98877-1203").to_numpy()
print("positions without the phone:",
      sorted(position[scam].tolist()))
