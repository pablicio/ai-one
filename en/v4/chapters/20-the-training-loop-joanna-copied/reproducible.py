import torch
from torch import nn

from reader.data import MNIST
from reader.model import MLP
from reader.train import (evaluate, set_seed, batches,
                          train_epoch)

train, test = MNIST("train"), MNIST("test")
weights = []
for run in (1, 2):
    set_seed(0)
    model = MLP((100,), normalize=True, dropout=0.2)
    optimizer = torch.optim.Adam(model.parameters())
    loss_fn = nn.CrossEntropyLoss()
    loader = batches(train, 64, seed=1)
    for epoch in range(2):
        train_epoch(model, loader, optimizer, loss_fn)
    _, accuracy = evaluate(model, batches(test, 1000), loss_fn)
    print(f"run {run}: test {accuracy:.2%}")
    weights.append(model.state_dict())

same = all(torch.equal(weights[0][k], weights[1][k])
           for k in weights[0])
print("the weights of the two runs are identical:", same)
