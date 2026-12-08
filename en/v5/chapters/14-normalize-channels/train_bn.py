import matplotlib.pyplot as plt
import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.resnet import small_resnet
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")
fig, ax = plt.subplots(figsize=(6, 3.6))
for rate in (1e-3, 1e-2):
    for normalize in (False, True):
        set_seed(0, cores=4)
        net = small_resnet(3, normalize)
        optimizer = torch.optim.Adam(net.parameters(),
                                     lr=rate)
        loader = batches(train, 64, seed=1)
        losses = [train_epoch(net, loader, optimizer,
                              nn.CrossEntropyLoss())
                  for _ in range(10)]
        acc = accuracy(net, batches(valid, 256))
        with_ = "with" if normalize else "no"
        name = f"lr {rate:g}, {with_} BN"
        print(f"{name:17} loss {losses[-1]:.3f};"
              f" acc {acc:.1%}")
        ax.plot(range(1, 11), losses, marker="o", label=name)
torch.save(net.state_dict(), "resnet_bn.pt")
ax.set_xlabel("epoch")
ax.set_ylabel("training loss")
ax.legend()
fig.tight_layout()
fig.savefig("normaliza.png", dpi=300)
