import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from delinquencies import PROFILE
from wide import wide_table

t, X = wide_table()
pca = make_pipeline(StandardScaler(), PCA(2))
points = pca.fit_transform(X)
# the four groups from chapter 22
groups = make_pipeline(StandardScaler(),
                       KMeans(4, n_init=10, random_state=0))
t["group"] = groups.fit_predict(t[PROFILE])

names = ["tight veterans", "early newcomers",
         "repeaters", "long-term newcomers"]
fig, ax = plt.subplots(figsize=(7, 5))
for g, name in enumerate(names):
    p = points[t["group"] == g]
    ax.scatter(p[:, 0], p[:, 1], s=4, alpha=0.5, label=name)
ax.set_xlabel("first component")
ax.set_ylabel("second component")
ax.legend(markerscale=4)
fig.tight_layout()
fig.savefig("map.png", dpi=300)
