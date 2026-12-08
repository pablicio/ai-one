import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from wide import wide_table

t, X = wide_table()
pca = PCA().fit(StandardScaler().fit_transform(X))
cumulative = np.cumsum(pca.explained_variance_ratio_)
for target in [0.5, 0.8, 0.95]:
    n = int(np.searchsorted(cumulative, target)) + 1
    print(f"{target:.0%} of the variance: {n:2} components")
print(f"the two of the map: {cumulative[1]:.1%}")
