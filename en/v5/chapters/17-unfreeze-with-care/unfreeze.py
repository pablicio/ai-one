import matplotlib.pyplot as plt
import torch
from torch import nn

from leaf.tune import assemble, by_layers, probe
from leaf.dataset import Leaves
from leaf.train import accuracy, set_seed, batches

train, valid = Leaves("train"), Leaves("validation")
MARKS = (1, 2, 3, 5, 8, 12, 20, 30)
STRATEGIES = {
    "all, lr 1e-3": lambda r: [{"params": r.parameters(),
                                "lr": 1e-3}],
    "all, lr 1e-4": lambda r: [{"params": r.parameters(),
                                "lr": 1e-4}],
    "by layers": lambda r: by_layers(
        r, (1e-5, 3e-5, 1e-4, 3e-4, 1e-3)),
}
set_seed(0, cores=4)
net = assemble()
start = accuracy(net, batches(valid, 256))
print("strategy        1 batch  5 batches  3 epochs  digits")
print(f"frozen       {'-':>8} {'-':>8} {start:9.1%}"
      f" {probe(net[1]):8.1%}")
fig, ax = plt.subplots(figsize=(6, 3.4))
for name, groups in STRATEGIES.items():
    set_seed(0, cores=4)
    net = assemble()
    optimizer = torch.optim.Adam(groups(net[1]))
    curve, batch = [start], 0
    for epoch in range(3):
        for x, y in batches(train, 64, seed=1 + epoch):
            net.train()
            optimizer.zero_grad()
            nn.functional.cross_entropy(net(x), y).backward()
            optimizer.step()
            batch += 1
            if batch in MARKS:
                curve.append(accuracy(net, batches(valid, 256)))
    end = accuracy(net, batches(valid, 256))
    one, five = curve[1], curve[4]
    print(f"{name:13} {one:8.1%} {five:8.1%} {end:9.1%}"
          f" {probe(net[1]):8.1%}")
    ax.plot((0, *MARKS), curve, marker="o", label=name)
ax.axhline(start, color="gray", ls="--", label="frozen")
ax.set_xlabel("fine-tuning batches")
ax.set_ylabel("accuracy on validation")
ax.legend()
fig.tight_layout()
fig.savefig("primeiros_lotes.png", dpi=300)
