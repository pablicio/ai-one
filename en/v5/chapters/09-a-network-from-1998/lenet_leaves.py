import torch
import torch.nn.functional as F
from torch import nn

from leaf.dataset import Leaves
from leaf.networks import lenet
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch


def reduced(split):
    """The photos of the split, reduced to 32 × 32 by the mean."""
    data = Leaves(split)
    x = data.images.float()
    x = F.interpolate(x, size=32, mode="area")
    data.images = x.round().to(torch.uint8)
    return data


set_seed(0)
train, valid = reduced("train"), reduced("validation")
net = lenet(channels=3, classes=6)
optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(train, 64, seed=1)
for epoch in range(1, 31):
    train_epoch(net, loader, optimizer,
                nn.CrossEntropyLoss())
    if epoch % 10 == 0:
        hit = accuracy(net, batches(valid, 256))
        print(f"epoch {epoch:2}: validation {hit:.1%}")
