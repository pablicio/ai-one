import torch

from leaf.dataset import CLASSES, split, table
from leaf.borrowed import train_head

matrices = torch.load("features.pt")
xt, yt = matrices["train"]
xv, yv = matrices["validation"]
rows = {q: [f for f in table() if split(f["farm"]) == q]
        for q in ("train", "validation")}
vt, vv = (torch.tensor([CLASSES.index(f["truth"])
                        for f in ls])
          for ls in rows.values())


@torch.no_grad()
def label_chance(head, x, y):
    """The probability the head gives to the annotated label."""
    p = torch.softmax(head(x), dim=1)
    return p[torch.arange(len(y)), y]


# training: each farm is judged by a head that did not see it
farms = sorted({f["farm"] for f in rows["train"]})
fold = torch.tensor([farms.index(f["farm"]) % 5
                     for f in rows["train"]])
chance = torch.zeros(len(yt))
for k in range(5):
    out, inside = fold != k, fold == k
    head = train_head(xt[out], yt[out])
    chance[inside] = label_chance(head, xt[inside],
                                  yt[inside])
wrong = yt != vt
order = chance.argsort()        # the most suspect first
print(f"train: {wrong.sum()} wrong labels in {len(yt)}")
for k in (25, 50, 100):
    print(f"  reviewing the {k:3} most suspect, you find"
          f" {wrong[order[:k]].sum():2} errors")

head = train_head(xt, yt)
chance = label_chance(head, xv, yv)
wrong = yv != vv
order = chance.argsort()
print(f"validation: {wrong.sum()} wrong labels"
      f" in {len(yv)}")
for k in (10, 30):
    print(f"  reviewing the {k:3} most suspect, you find"
          f" {wrong[order[:k]].sum():2} errors")
