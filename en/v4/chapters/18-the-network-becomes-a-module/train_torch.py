import torch
from torch import nn

from reader.model import MLP, count_parameters
from numpy_mlp.data import mnist_vectors

torch.manual_seed(0)
(X, y), (Xv, yv), _ = mnist_vectors()
X, y = torch.tensor(X), torch.tensor(y).long()   # copy
Xv, yv = torch.tensor(Xv), torch.tensor(yv).long()

model = MLP()
print(model)
print(f"parameters: {count_parameters(model):,}")
loss_fn = nn.CrossEntropyLoss()          # softmax + entropy
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

for epoch in range(1, 11):
    order = torch.randperm(len(X))
    for k in range(0, len(X), 64):
        i = order[k:k + 64]
        loss = loss_fn(model(X[i]), y[i])
        optimizer.zero_grad()            # zero
        loss.backward()                  # differentiate
        optimizer.step()                 # one step
    with torch.no_grad():
        predicted = model(Xv).argmax(dim=1)
        accuracy = (predicted == yv).float().mean()
    if epoch % 2 == 0:
        print(f"epoch {epoch:2}: validation {accuracy:.2%}")
