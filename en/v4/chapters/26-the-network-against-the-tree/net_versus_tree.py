import pandas as pd
import torch
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import log_loss, roc_auc_score
from torch import nn
from torch.utils.data import TensorDataset

from reader.train import set_seed, batches, train_epoch

t = pd.read_csv("data/no_show.csv")
t["city"] = t["city"].astype("category")
t["summer"] = t["sitting"].str.startswith("summer")
test = (t["sitting"] == "summer 2026").to_numpy(copy=True)
X, y = t.drop(columns=["sitting", "missed"]), t["missed"]


def score(name, p):
    """Per candidate and per city, in the summer of 2026."""
    target = y[test]
    summed = pd.DataFrame({"city": t["city"][test],
                           "predicted": p, "missed": target})
    c = summed.groupby("city", observed=True).sum()
    error = (c["predicted"] - c["missed"]).abs().sum()
    print(f"{name:24} {log_loss(target, p):8.4f}"
          f" {roc_auc_score(target, p):6.3f} {error:7.0f}")


def net(A, seed):
    """Train the MLP and return the probability on the test."""
    set_seed(seed)
    mlp = nn.Sequential(nn.Linear(A.shape[1], 64), nn.ReLU(),
                        nn.Linear(64, 64), nn.ReLU(),
                        nn.Linear(64, 1), nn.Flatten(0))
    optimizer = torch.optim.Adam(mlp.parameters())
    target = torch.tensor(y.to_numpy(), dtype=torch.float32)
    train = TensorDataset(A[~test], target[~test])
    loader = batches(train, 256, seed=seed)
    for epoch in range(10):
        train_epoch(mlp, loader, optimizer,
                    nn.BCEWithLogitsLoss())
    with torch.no_grad():
        return torch.sigmoid(mlp.eval()(A[test])).numpy()


print(f"{'':24} {'log loss':>8} {'AUC':>6} {'city':>7}")
previous = t[t["sitting"] == "summer 2025"]
rate = previous.groupby("city", observed=True)["missed"]
score("previous summer's rate",
      t["city"][test].map(rate.mean()).astype(float))

for seed in range(3):
    tree = HistGradientBoostingClassifier(
        categorical_features="from_dtype",
        random_state=seed)
    tree.fit(X[~test], y[~test])
    p = tree.predict_proba(X[test])[:, 1]
    score(f"trees, seed {seed}", p)

columns = pd.get_dummies(X, columns=["city"]).astype(float)
raw = torch.tensor(columns.to_numpy(), dtype=torch.float32)
mean, std = raw[~test].mean(0), raw[~test].std(0)
score("raw MLP, seed 0", net(raw, 0))
for seed in range(3):
    score(f"MLP, seed {seed}",
          net((raw - mean) / std, seed))
