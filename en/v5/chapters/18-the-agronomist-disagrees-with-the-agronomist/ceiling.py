import torch

from leaf.dataset import CLASSES, split, table
from leaf.borrowed import train_head

matrices = torch.load("features.pt")
xt, yt = matrices["train"]          # Dr. Edson's labels
xv, yv = matrices["validation"]


def truth(which):
    """What the generator drew, in Leaves order."""
    return torch.tensor([CLASSES.index(f["truth"])
                         for f in table()
                         if split(f["farm"]) == which])


vt, vv = truth("train"), truth("validation")
print(f"wrong labels: train {(yt != vt).sum()}"
      f" of {len(yt)}, validation {(yv != vv).sum()}"
      f" of {len(yv)}")
print("trained with          measured by Edson  by the truth")
for name, target in [("Edson's labels", yt),
                     ("what was drawn", vt)]:
    predicted = train_head(xt, target)(xv).argmax(dim=1)
    against_edson = (predicted == yv).float().mean()
    against_truth = (predicted == vv).float().mean()
    print(f"{name:20} {against_edson:17.1%}"
          f" {against_truth:13.1%}")
