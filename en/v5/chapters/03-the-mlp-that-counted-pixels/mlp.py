from pathlib import Path

import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.train import accuracy, set_seed, batches
from leaf.train import train_epoch

set_seed(0)
train, valid = Leaves("train"), Leaves("validation")
mlp = nn.Sequential(nn.Flatten(),
                    nn.Linear(3 * 128 * 128, 256), nn.ReLU(),
                    nn.Linear(256, 6))
for name, p in mlp.named_parameters():
    shape = str(tuple(p.shape))
    print(f"{name:9} {shape:13} {p.numel():>11,}")
total = sum(p.numel() for p in mlp.parameters())
print(f"{'total':23} {total:>11,}\n")

optimizer = torch.optim.Adam(mlp.parameters(), lr=1e-4)
loader = batches(train, 64, seed=1)
for epoch in range(1, 11):
    loss = train_epoch(mlp, loader, optimizer,
                       nn.CrossEntropyLoss())
    if epoch % 3 == 0 or epoch == 10:
        acc = accuracy(mlp, batches(valid, 256))
        print(f"epoch {epoch:2}: loss {loss:.3f},"
              f" validation {acc:.1%}")
Path("models").mkdir(exist_ok=True)
torch.save(mlp.state_dict(), "models/mlp.pt")
