import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from delinquencies import PROFILE, late_ones

X = StandardScaler().fit_transform(late_ones()[PROFILE])
ks = range(2, 9)
inertias, silhouettes = [], []
print(" k   inertia  silhouette")
for k in ks:
    km = KMeans(k, n_init=10, random_state=0).fit(X)
    s = silhouette_score(X, km.labels_)
    inertias.append(km.inertia_)
    silhouettes.append(s)
    print(f"{k:2} {km.inertia_:9,.0f} {s:9.3f}")

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.5))
a.plot(ks, inertias, marker="o")
a.set_title("inertia (elbow)")
b.plot(ks, silhouettes, marker="o")
b.set_title("mean silhouette")
for ax in (a, b):
    ax.set_xlabel("number of groups")
fig.tight_layout()
fig.savefig("elbow.png", dpi=300)
