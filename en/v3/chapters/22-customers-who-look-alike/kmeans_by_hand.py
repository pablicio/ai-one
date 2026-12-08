import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from delinquencies import PROFILE, late_ones

X = StandardScaler().fit_transform(late_ones()[PROFILE])
K = 4
draw = np.random.default_rng(0)
centers = X[draw.choice(len(X), size=K, replace=False)]

for step in range(1, 101):
    # 1. each point goes to the nearest center
    dif = X[:, None, :] - centers[None, :, :]
    dist = (dif**2).sum(axis=2)
    group = dist.argmin(axis=1)
    inertia = dist[np.arange(len(X)), group].sum()
    # 2. each center goes to the mean of its points
    new = np.array([X[group == k].mean(axis=0)
                    for k in range(K)])
    if step <= 3 or np.allclose(new, centers):
        print(f"step {step:2}: inertia {inertia:9,.0f}")
    if np.allclose(new, centers):
        break
    centers = new

km = KMeans(K, n_init=10, random_state=0).fit(X)
print(f"\nscikit-learn:  inertia {km.inertia_:9,.0f}")
