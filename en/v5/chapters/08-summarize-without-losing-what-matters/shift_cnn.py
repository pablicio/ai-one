from pathlib import Path

import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.networks import dense_net, global_net
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

train, valid = Leaves("train"), Leaves("validation")
originals = valid.images.clone()
SHIFTS = [0, 1, 3, 5, 8, 16, 32]
header = "".join(f"{d:>7}" for d in SHIFTS)
print(f"{'pixels':>14}{header}")
nets = [("dense at end", dense_net),
        ("global mean", global_net)]
for name, constructor in nets:
    set_seed(0)
    net = constructor()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(10):
        train_epoch(net, loader, optimizer,
                    nn.CrossEntropyLoss())
    line = f"{name:14}"
    for d in SHIFTS:
        valid.images = torch.roll(originals, d, dims=3)
        line += f"{accuracy(net, batches(valid, 256)):7.1%}"
    print(line)
valid.images = originals
Path("models").mkdir(exist_ok=True)
torch.save(net.state_dict(), "models/cnn_global.pt")
