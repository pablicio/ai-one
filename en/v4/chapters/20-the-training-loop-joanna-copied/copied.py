import torch
from torch import nn
from torch.utils.data import DataLoader

from reader.data import MNIST
from reader.model import MLP

# the tutorial loop, as Joana copied it
for run in (1, 2):
    model = MLP((100,), normalize=True, dropout=0.2)
    optimizer = torch.optim.Adam(model.parameters())
    loss_fn = nn.CrossEntropyLoss()
    train = DataLoader(MNIST("train"), batch_size=64,
                       shuffle=True)
    for epoch in range(2):
        for x, y in train:
            loss = loss_fn(model(x), y)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
    Xt, yt = MNIST("test")[:]
    accuracy = (model(Xt).argmax(dim=1) == yt).float().mean()
    print(f"run {run}: test {accuracy:.2%}")
