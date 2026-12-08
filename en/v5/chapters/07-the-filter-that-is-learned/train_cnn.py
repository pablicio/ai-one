from pathlib import Path

import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

set_seed(0)
train, valid = Leaves("train"), Leaves("validation")
net = nn.Sequential(
    nn.Conv2d(3, 16, 5, stride=2, padding=2), nn.ReLU(),
    nn.Conv2d(16, 32, 3, stride=2, padding=1), nn.ReLU(),
    nn.Conv2d(32, 64, 3, stride=2, padding=1), nn.ReLU(),
    nn.Flatten(), nn.Linear(64 * 16 * 16, 6))
for name, p in net.named_parameters():
    if name.endswith("weight"):
        shape = str(tuple(p.shape))
        print(f"{name:9} {shape:18} {p.numel():>7,}")
total = sum(p.numel() for p in net.parameters())
print(f"total, with the biases: {total:,}\n")

optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(train, 64, seed=1)
for epoch in range(1, 11):
    loss = train_epoch(net, loader, optimizer,
                       nn.CrossEntropyLoss())
    if epoch % 3 == 0 or epoch == 10:
        hit = accuracy(net, batches(valid, 256))
        print(f"epoch {epoch:2}: loss {loss:.3f},"
              f" validation {hit:.1%}")
Path("models").mkdir(exist_ok=True)
torch.save(net.state_dict(), "models/cnn.pt")
