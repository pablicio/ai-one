import torch

from leaf.detection import Windows, loss, window_net
from leaf.train import set_seed, batches

set_seed(0, cores=4)
train = Windows("train")
net = window_net()
optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(train, 32, seed=1)
for epoch in range(1, 16):
    net.train()
    total = 0.0
    for x, target, offset in loader:
        optimizer.zero_grad()
        p = loss(net(x), target, offset)
        p.backward()
        optimizer.step()
        total += p.item() * len(x)
    if epoch % 5 == 0:
        mean = total / len(train)
        print(f"epoch {epoch:2}: loss {mean:.4f}")
torch.save(net.state_dict(), "windows.pt")
