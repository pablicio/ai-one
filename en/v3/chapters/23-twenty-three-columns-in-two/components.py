import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from wide import wide_table

t, X = wide_table()
Z = StandardScaler().fit_transform(X)
pca = PCA(n_components=2).fit(Z)
weights = pd.DataFrame(pca.components_.T, index=X.columns,
                       columns=["pc1", "pc2"])
for pc in weights:
    order = weights[pc].abs().sort_values(ascending=False)
    largest = order.index
    print(f"{pc}:")
    print(weights.loc[largest[:5], pc].round(2).to_string())
