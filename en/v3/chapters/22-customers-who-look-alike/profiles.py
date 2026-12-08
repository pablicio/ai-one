import pandas as pd
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from delinquencies import PROFILE, late_ones

t = late_ones()
model = make_pipeline(StandardScaler(),
                      KMeans(4, n_init=10, random_state=0))
t["group"] = model.fit_predict(t[PROFILE])

print("loans per group:", t["group"].value_counts()
      .sort_index().tolist())
profile = t.groupby("group")[PROFILE + ["reached_90"]].mean()
pd.set_option("display.float_format", "{:,.2f}".format)
print(profile.T)
