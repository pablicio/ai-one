import pickle
from collections import Counter

from inspect_pickle import outside_expected, imported
from risk.champion import trained

data = pickle.dumps(trained())     # our model, in bytes
names = imported(data)
print(f"{len(data):,} bytes; {len(names)} names imported")
print(Counter(n.split(".")[0] for n in names))
out = outside_expected(names)
print("outside the expected list:", out or "none")
