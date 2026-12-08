import torch

from leaf.train import set_seed, batches
from leaf.yolo import Grid, MiniYolo, loss

anchors = torch.load("anchors.pt")
set_seed(0, cores=4)
train = Grid("train", anchors)
net = MiniYolo(anchors)
n = sum(p.numel() for p in net.parameters())
print(f"{n:,} parameters")
optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
loader = batches(train, 32, seed=1)
for epoch in range(1, 21):
    net.train()
    total = 0.0
    for x, target in loader:
        optimizer.zero_grad()
        p = loss(net(x), target)
        p.backward()
        optimizer.step()
        total += p.item() * len(x)
    if epoch % 5 == 0:
        mean = total / len(train)
        print(f"epoch {epoch:2}: loss {mean:.3f}")
torch.save(net.state_dict(), "yolo.pt")
