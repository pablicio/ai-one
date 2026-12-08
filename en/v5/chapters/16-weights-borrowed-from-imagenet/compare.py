import torch
from torch import nn

from leaf.dataset import CLASSES, Leaves
from leaf.borrowed import train_head
from leaf.networks import global_net
from leaf.train import set_seed, batches, predict
from leaf.train import train_epoch

MINER = CLASSES.index("leaf-miner")


def line(name, predicted, true):
    total = (predicted == true).float().mean()
    miner = (predicted[true == MINER] == MINER).float().mean()
    print(f"{name:26} {total:7.1%} {miner:9.0%}")


print("net                        accuracy  leaf-miner")
set_seed(0, cores=4)
net = global_net()
optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(Leaves("train"), 64, seed=1)
for _ in range(10):
    train_epoch(net, loader, optimizer,
                nn.CrossEntropyLoss())
line("from scratch, 10 epochs", *predict(net, batches(
    Leaves("validation"), 256)))

matrices = torch.load("features.pt")
xt, yt = matrices["train"]
xv, yv = matrices["validation"]
head = train_head(xt, yt)
line("ResNet-18 + new head", head(xv).argmax(dim=1), yv)
print("parameters trained in the head:",
      sum(p.numel() for p in head.parameters()))
