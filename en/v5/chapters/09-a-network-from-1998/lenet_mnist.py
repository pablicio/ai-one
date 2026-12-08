import torch
import torch.nn.functional as F
from torch import nn
from torch.utils.data import TensorDataset

from leaf.networks import lenet
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch
from mnist import load


def tensors(split):
    """The digits with a frame of 2: the 32 × 32 of 1998."""
    images, labels = load(split)
    x = torch.tensor(images / 255, dtype=torch.float32)
    x = x[:, None]                      # one channel only
    return TensorDataset(F.pad(x, (2, 2, 2, 2)),
                         torch.tensor(labels).long())


set_seed(0)
train, test = tensors("train"), tensors("test")
net = lenet()
for name, p in net.named_parameters():
    if name.endswith("weight"):
        shape = str(tuple(p.shape))
        print(f"{name:9} {shape:16} {p.numel():>7,}")
total = sum(p.numel() for p in net.parameters())
print(f"total, with the biases: {total:,}")
optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(train, 64, seed=1)
for epoch in range(1, 4):
    train_epoch(net, loader, optimizer,
                nn.CrossEntropyLoss())
    hit = accuracy(net, batches(test, 1000))
    print(f"epoch {epoch}: test {hit:.2%}")
