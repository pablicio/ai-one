import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from wide import wide_table

t, X = wide_table()
print("columns:", X.shape[1])
Z = StandardScaler().fit_transform(X)

# the covariance matrix of the standardized columns
C = np.cov(Z, rowvar=False)
values, vectors = np.linalg.eigh(C)
order = np.argsort(values)[::-1]       # from largest to smallest
values, vectors = values[order], vectors[:, order]
explained = values / values.sum()

pca = PCA().fit(Z)
sk = pca.explained_variance_ratio_
print("variance explained by the first five:")
print("  by hand:      ", explained[:5].round(3))
print("  scikit-learn:", sk[:5].round(3))
# the sign of an eigenvector is arbitrary: compare without it
same = np.allclose(np.abs(vectors.T),
                   np.abs(pca.components_))
print("same directions:", same)
