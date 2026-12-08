import matplotlib.pyplot as plt
import torch

from leaf.borrowed import train_head

m = torch.load("features.pt")
(xt, yt), (xv, yv) = m["train"], m["validation"]
START, BATCH, BUDGET = 50, 50, 500


def accuracy(labeled):
    head = train_head(xt[labeled], yt[labeled])
    with torch.no_grad():
        predicted = head(xv).argmax(dim=1)
        confidence = head(xt).softmax(dim=1).max(dim=1).values
    uncertainty = 1 - confidence
    return (predicted == yv).float().mean().item(), uncertainty


def round_(strategy, seed):
    """One curve, from the initial draw to the whole budget."""
    rng = torch.Generator().manual_seed(seed)
    order = torch.randperm(len(yt), generator=rng)
    labeled = order[:START].tolist()
    curve = []
    while True:
        a, uncertainty = accuracy(labeled)
        curve.append(a)
        if len(labeled) >= BUDGET:
            return curve
        free = torch.ones(len(yt), dtype=torch.bool)
        free[labeled] = False
        if strategy == "at random":
            candidates = order[free[order]]
        else:                          # the ones of lowest confidence
            score = uncertainty.masked_fill(~free, -1)
            candidates = score.argsort(descending=True)
        labeled += candidates[:BATCH].tolist()


photos = list(range(START, BUDGET + 1, BATCH))
fig, ax = plt.subplots(figsize=(6, 3.4))
marks = "".join(f"{n:6}" for n in photos[::3])
print("photos labeled:   " + marks)
for strategy in ("at random", "uncertainty"):
    curves = torch.tensor([round_(strategy, s)
                           for s in range(5)])
    mean = curves.mean(dim=0)
    print(f"{strategy:16}  " + "".join(f"{a:6.1%}"
                                       for a in mean[::3]))
    ax.plot(photos, mean, marker="o", label=strategy)
all_of_them = accuracy(list(range(len(yt))))[0]
print(f"with the {len(yt)} photos labeled: {all_of_them:.1%}")
ax.axhline(all_of_them, color="gray", ls="--",
           label="all the photos")
ax.set_xlabel("photos labeled")
ax.set_ylabel("accuracy on validation")
ax.legend()
fig.tight_layout()
fig.savefig("active.png", dpi=300)
