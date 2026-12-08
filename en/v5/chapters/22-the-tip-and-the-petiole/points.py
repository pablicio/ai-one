import torch
from torch import nn

from leaf.points import RotatedPoints, Heatmaps, Points
from leaf.points import Regression, angle
from leaf.train import set_seed, batches

train = Points("train", rotate=True)
tests = {q: RotatedPoints(q) for q in ("upright", "rotated")}
print("net        photos  tip    petiole  angle: median"
      "  > 20°")
for name, Net in (("regression", Regression), ("heatmaps", Heatmaps)):
    set_seed(0, cores=4)
    net = Net()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(30):
        net.train()
        for x, p in loader:
            optimizer.zero_grad()
            nn.functional.l1_loss(net(x), p).backward()
            optimizer.step()
    net.eval()
    for which, test in tests.items():
        with torch.no_grad():
            predicted = net(test.x) * 128
        err = (predicted - test.points).norm(dim=2)  # pixels
        spin = angle(predicted) - angle(test.points)
        spin = (spin + 180) % 360 - 180    # from -180 to 180
        tip, petiole = err.mean(dim=0)
        median = spin.abs().median()
        far = (spin.abs() > 20).float().mean()
        print(f"{name:10} {which:8} {tip:5.1f} px"
              f" {petiole:5.1f} px {median:9.1f}°"
              f" {far:8.1%}")
    torch.save(net.state_dict(), f"points_{name}.pt")
