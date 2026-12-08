import torch

from leaf.dataset import CLASSES, split, table
from leaf.borrowed import train_head

matrices = torch.load("features.pt")
xt, _ = matrices["train"]
xv, _ = matrices["validation"]
vt, vv = (torch.tensor([CLASSES.index(f["truth"])
                        for f in table()
                        if split(f["farm"]) == q])
          for q in ("train", "validation"))
SUN, RUST = CLASSES.index("sunscald"), CLASSES.index("rust")
rng = torch.Generator().manual_seed(0)


def at_random(rate):
    """Swap a fraction of the labels for any class."""
    y = vt.clone()
    swap = torch.rand(len(y), generator=rng) < rate
    y[swap] = torch.randint(0, 6, (int(swap.sum()),),
                            generator=rng)
    return y


def sun_becomes_rust(rate):
    """Label as rust a fraction of the sunscald leaves."""
    y = vt.clone()
    suns = (vt == SUN).nonzero().flatten()
    order = torch.randperm(len(suns), generator=rng)
    y[suns[order[:int(rate * len(suns))]]] = RUST
    return y


print("noise in training         accuracy  sun  sun → rust")
cases = [("none", vt), ("20% at random", at_random(0.2)),
         ("40% at random", at_random(0.4)),
         ("40% of sun → rust", sun_becomes_rust(0.4))]
for name, y in cases:
    predicted = train_head(xt, y)(xv).argmax(dim=1)
    sun = predicted[vv == SUN]
    print(f"{name:23} {(predicted == vv).float().mean():6.1%}"
          f" {(sun == SUN).float().mean():4.0%}"
          f" {(sun == RUST).sum():6} of {len(sun)}")
