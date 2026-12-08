from collections import Counter

import numpy as np
import torch
from sklearn.metrics import roc_auc_score
from torch.utils.data import TensorDataset

from leaf.dataset import Leaves
from leaf.borrowed import extract, extractor, train_head
from leaf.quality import check, ruin, not_leaf
from leaf.quality import tensors
from leaf.train import set_seed

set_seed(0, cores=4)
s = np.random.default_rng(29)
valid = Leaves("validation")
photos = valid.images.permute(0, 2, 3, 1).numpy()     # N×H×W×C
y = valid.labels
groups = {"normal": list(photos)}
for kind in ("dark", "flash", "blurry", "finger"):
    groups[kind] = [ruin(f, kind, s) for f in photos]
groups["no leaf"] = [not_leaf(s, t) for t in ["ground"] * 100
                     + ["blob"] * 100]

xt, yt = torch.load("features.pt")["train"]
head = train_head(xt, yt)
resnet = extractor()
train_norm = torch.nn.functional.normalize(xt, dim=1)
print("photos     accuracy  refused  on accepted  reasons")
scores = {}
for name, lst in groups.items():
    labels = torch.zeros(len(lst), dtype=torch.long)
    data = TensorDataset(tensors(lst), labels)
    f, _ = extract(resnet, data)
    with torch.no_grad():
        p = head(f).softmax(dim=1)
    unit = torch.nn.functional.normalize(f, dim=1)
    neighbor = (unit @ train_norm.T).max(dim=1).values
    scores[name] = (p.max(dim=1).values, neighbor)
    reasons = [check(photo) for photo in lst]
    accept = torch.tensor([m is None for m in reasons])
    refuse = 1 - accept.float().mean()
    count = Counter(m for m in reasons if m)
    text = ", ".join(f"{m} {n}"
                     for m, n in count.most_common(2))
    acc = on = "-"
    if name != "no leaf":
        right = (p.argmax(dim=1) == y).float()
        acc = f"{right.mean():.1%}"
        if accept.any():
            on = f"{right[accept].mean():.1%}"
    print(f"{name:10} {acc:>7} {refuse:10.0%} {on:>12}"
          f"  {text}")

print("\nseparating 'no leaf' from normal (AUROC):")
for i, name in enumerate(("head confidence",
                          "similarity to training")):
    normal = scores["normal"][i]
    strange = scores["no leaf"][i]
    label = np.r_[np.ones(len(normal)),
                  np.zeros(len(strange))]
    score = torch.cat([normal, strange]).numpy()
    print(f"  {name:24} {roc_auc_score(label, score):.3f}")

threshold = scores["normal"][1].quantile(0.01)       # accept 99%
caught = (scores["no leaf"][1] < threshold).float().mean()
print(f"\nthreshold that accepts 99% of the normals: {threshold:.3f};")
print(f"with it, similarity refuses {caught:.0%}"
      " of the no-leaf ones")
