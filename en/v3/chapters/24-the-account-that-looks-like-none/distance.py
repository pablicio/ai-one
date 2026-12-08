from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

from recent import COLUMNS, recent

r = recent()
columns = COLUMNS + ["same_phone"]
Z = StandardScaler().fit_transform(r[columns])
phone = r["reference_phone"]
scam = (phone == "(71) 98877-1203").to_numpy()

for k in [5, 20]:
    # k + 1 neighbors: each point's nearest is itself
    neigh = NearestNeighbors(n_neighbors=k + 1).fit(Z)
    dist, _ = neigh.kneighbors(Z)
    score = dist[:, 1:].mean(axis=1)
    position = (-score).argsort().argsort() + 1
    nine = position[scam]
    print(f"k = {k:2}: the nine between positions"
          f" {nine.min():,} and {nine.max():,}")
