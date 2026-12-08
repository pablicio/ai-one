from pathlib import Path

import torch
from torch import nn

from reader.load import ARCHITECTURE
from reader.data import MNIST
from reader.model import MLP
from reader.train import (evaluate, set_seed, batches,
                          train_epoch)

set_seed(0)
train, test = MNIST("train"), MNIST("test")
model = MLP(**ARCHITECTURE)
optimizer = torch.optim.Adam(model.parameters())
schedule = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer,
                                                      T_max=8)
loss_fn = nn.CrossEntropyLoss()
loader = batches(train, 64, seed=1)
for epoch in range(1, 9):
    train_epoch(model, loader, optimizer, loss_fn)
    schedule.step()               # the cosine, once per epoch
_, accuracy = evaluate(model, batches(test, 1000), loss_fn)
print(f"MNIST, test: {accuracy:.2%}")
Path("models").mkdir(exist_ok=True)
torch.save(model.state_dict(), "models/reader_mnist.pt")
