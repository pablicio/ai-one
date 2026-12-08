from pathlib import Path

import torch
from torch import nn
from torch.utils.data import ConcatDataset, Subset

from reader.load import reader
from reader.data import MNIST, CardBoxes
from reader.train import (evaluate, set_seed, batches,
                          train_epoch)

cards = CardBoxes("train")
mnist = Subset(MNIST("train"), range(10_000))
valid, test = CardBoxes("validation"), MNIST("test")
loss_fn = nn.CrossEntropyLoss()


def measure(model, name):
    _, a = evaluate(model, batches(test, 1000), loss_fn)
    _, b = evaluate(model, batches(valid, 1000), loss_fn)
    print(f"{name:26} {a:7.2%} {b:9.2%}")


print(f"{'':26} {'MNIST':>7} {'cards':>9}")
measure(reader(), "before tuning")
recipes = [("cards only, rate 1e-3", cards, 1e-3),
           ("cards only, rate 1e-4", cards, 1e-4),
           ("cards + MNIST, 1e-4",
            ConcatDataset([cards, mnist]), 1e-4)]
for name, data, rate in recipes:
    set_seed(0)
    model = reader()              # start from the MNIST reader
    optimizer = torch.optim.Adam(model.parameters(), lr=rate)
    loader = batches(data, 64, seed=1)
    for epoch in range(5):
        train_epoch(model, loader, optimizer, loss_fn)
    measure(model, name)

Path("models").mkdir(exist_ok=True)
torch.save(model.state_dict(), "models/reader_house.pt")
