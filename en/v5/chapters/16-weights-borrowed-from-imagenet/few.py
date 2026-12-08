import matplotlib.pyplot as plt
import torch
from torch import nn
from torch.utils.data import Subset

from leaf.dataset import Leaves
from leaf.borrowed import train_head
from leaf.networks import global_net
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")
matrices = torch.load("features.pt")
xt, yt = matrices["train"]
xv, yv = matrices["validation"]
generator = torch.Generator().manual_seed(0)
draw = torch.randperm(len(train), generator=generator)
FRACTIONS = (0.05, 0.1, 0.25, 1.0)
scratch, borrowed = [], []
print("photos  epochs  from scratch  borrowed")
for fraction in FRACTIONS:
    chosen = draw[:int(fraction * len(train))]
    head = train_head(xt[chosen], yt[chosen])
    borrowed.append((head(xv).argmax(dim=1) == yv)
                    .float().mean().item())
    epochs = int(30 / fraction ** 0.5)  # fewer photos, + epochs
    set_seed(0, cores=4)
    net = global_net()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    part = Subset(train, chosen.tolist())
    loader = batches(part, 64, seed=1)
    for _ in range(epochs):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
    scratch.append(accuracy(net, batches(valid, 256)))
    print(f"{len(chosen):5} {epochs:7} {scratch[-1]:8.1%}"
          f" {borrowed[-1]:11.1%}")

photos = [int(f * len(train)) for f in FRACTIONS]
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.plot(photos, scratch, marker="o", label="from scratch")
ax.plot(photos, borrowed, marker="s",
        label="frozen ResNet-18")
ax.set_xscale("log")
ax.set_xlabel("training photos")
ax.set_ylabel("accuracy on validation")
ax.legend()
fig.tight_layout()
fig.savefig("poucas.png", dpi=300)
