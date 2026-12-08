import matplotlib.pyplot as plt
import torch
from torch import nn
from torch.utils.data import TensorDataset

from reader.load import ARCHITECTURE
from reader.data import MNIST
from reader.model import MLP
from reader.train import (evaluate, set_seed, batches,
                          train_epoch)

train, test = MNIST("train"), MNIST("test")
# a single shuffled order, the same for every image
generator = torch.Generator().manual_seed(30)
order = torch.randperm(784, generator=generator)


def shuffle(d):
    x = d.images.reshape(-1, 784)[:, order]
    return TensorDataset(x.reshape(-1, 28, 28), d.labels)


for name, tr, te in [("pixels in place", train, test),
                     ("pixels shuffled", shuffle(train),
                      shuffle(test))]:
    set_seed(0)
    model = MLP(**ARCHITECTURE)
    optimizer = torch.optim.Adam(model.parameters())
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(
        optimizer, T_max=8)
    loss_fn = nn.CrossEntropyLoss()
    loader = batches(tr, 64, seed=1)
    for epoch in range(8):
        train_epoch(model, loader, optimizer, loss_fn)
        schedule.step()
    _, accuracy = evaluate(model, batches(te, 1000), loss_fn)
    print(f"{name:20} {accuracy:.2%}")

fig, axes = plt.subplots(2, 6, figsize=(9, 3.4))
mixed = shuffle(test)
for j in range(6):
    axes[0, j].imshow(test.images[j], cmap="gray_r")
    axes[1, j].imshow(mixed[j][0], cmap="gray_r")
    for ax in axes[:, j]:
        ax.axis("off")
fig.tight_layout()
fig.savefig("embaralhados.png", dpi=300)
