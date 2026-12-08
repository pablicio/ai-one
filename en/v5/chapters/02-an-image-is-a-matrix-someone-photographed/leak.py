import numpy as np

from leaf.dataset import open_photo, split, table

photos = table()
X = np.stack([open_photo(f["photo"], 32).ravel() for f in photos])
X = X / 255
label = np.array([f["label"] for f in photos])
leaf_id = np.array([f["leaf"] for f in photos])


def neighbor(test):
    """For each test photo, the most similar training one."""
    A, B = X[~test], X[test]
    d = (B ** 2).sum(1)[:, None] - 2 * B @ A.T \
        + (A ** 2).sum(1)[None, :]
    return np.flatnonzero(~test)[d.argmin(axis=1)]


rng = np.random.default_rng(0)
by_photo = rng.random(len(photos)) < 0.2
by_farm = np.array([split(f["farm"]) == "test"
                    for f in photos])
for name, test in [("by photo", by_photo),
                   ("by farm", by_farm)]:
    v, t = neighbor(test), np.flatnonzero(test)
    # the twin: another photo of the same leaf, in training
    twin = np.array([(leaf_id[~test] == leaf_id[i]).any()
                     for i in t])
    accuracy = (label[v] == label[t]).mean()
    found = (leaf_id[v] == leaf_id[t]) & twin
    print(f"{name:12} accuracy {accuracy:.1%};"
          f" with twin {twin.mean():.0%};"
          f" neighbor is the twin {found.sum()}")
