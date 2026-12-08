import matplotlib.pyplot as plt
import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.cost import parameters
from leaf.networks import small_resnet
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")
NETS = [("plain, 8 layers", 1, False),
        ("plain, 20 layers", 3, False),
        ("residual, 20 layers", 3, True)]
fig, ax = plt.subplots(figsize=(6, 3.6))
for name, blocks, residual in NETS:
    set_seed(0, cores=4)
    net = small_resnet(blocks, residual)
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    losses = [train_epoch(net, loader, optimizer,
                          nn.CrossEntropyLoss())
              for _ in range(10)]
    acc = accuracy(net, batches(valid, 256))
    print(f"{name:21} {parameters(net):8,} params;"
          f" loss {losses[-1]:.3f}; acc {acc:.1%}")
    ax.plot(range(1, 11), losses, marker="o", label=name)
ax.set_xlabel("epoch")
ax.set_ylabel("training loss")
ax.legend()
fig.tight_layout()
fig.savefig("curvas.png", dpi=300)
