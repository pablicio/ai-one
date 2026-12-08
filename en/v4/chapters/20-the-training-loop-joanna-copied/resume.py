import torch
from torch import nn

from reader.data import MNIST
from reader.model import MLP
from reader.train import (load, set_seed, batches,
                          save, train_epoch)

train = MNIST("train")
loss_fn = nn.CrossEntropyLoss()


def fresh():
    set_seed(0)
    model = MLP((100,), normalize=True, dropout=0.2)
    optimizer = torch.optim.Adam(model.parameters())
    return model, optimizer, batches(train, 64, seed=1)


# four epochs in a row
model, optimizer, loader = fresh()
for epoch in range(4):
    train_epoch(model, loader, optimizer, loss_fn)
straight = model.state_dict()

# two epochs, save, "power off", load, two more
model, optimizer, loader = fresh()
for epoch in range(2):
    train_epoch(model, loader, optimizer, loss_fn)
save("reader.pt", model, optimizer, loader, epoch=2)
del model, optimizer, loader

model, optimizer, loader = fresh()   # from scratch, again
start = load("reader.pt", model, optimizer, loader)
for epoch in range(start, 4):
    train_epoch(model, loader, optimizer, loss_fn)
resumed = model.state_dict()

print(f"resumed from epoch {start}")
same = all(torch.equal(straight[k], resumed[k])
           for k in straight)
print("4 epochs in a row and 2 + 2 give the same weights:", same)
print("the checkpoint stores:")
print("  " + ", ".join(torch.load("reader.pt")))
