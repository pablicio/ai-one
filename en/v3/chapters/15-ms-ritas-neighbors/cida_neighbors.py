import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

from risk.data import with_features, table, train_valid
from risk.models import NUMERIC

train, _ = train_valid(table())
loans = pd.read_csv("data/raw/loans.csv")
cida = with_features(loans[loans["customer_id"] == "C00000"].tail(1))

scale = StandardScaler().fit(train[NUMERIC])
A = scale.transform(train[NUMERIC])
c = scale.transform(cida[NUMERIC])

# by hand: the Euclidean distance from volume 1 to each loan
d = np.sqrt(((A - c) ** 2).sum(axis=1))
near = np.argsort(d)[:5]
customers = pd.read_csv("data/raw/customers.csv")
names = customers.set_index("customer_id")["name"]
for i in near:
    v = train.iloc[i]
    end = "paid" if v["target"] == 0 else "90 days"
    print(f"{names[v['customer_id']]:16} {v['business_type']:20}"
          f" {d[i]:5.2f}  {end}")
p_hand = train["target"].iloc[near].mean()
print(f"probability by hand:  {p_hand:.2f}")

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(A, train["target"])
p_knn = knn.predict_proba(c)[0, 1]
print(f"KNeighborsClassifier: {p_knn:.2f}")
