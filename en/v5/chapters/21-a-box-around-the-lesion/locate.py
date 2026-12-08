import torch

from leaf.boxes import iou
from leaf.localization import Lesions, LocalNet, loss
from leaf.train import set_seed, batches

print("target lesions  photos  mean IoU  IoU > 0.5  class")
for target in ("largest", "union"):
    train = Lesions("train", target)
    valid = Lesions("validation", target)
    set_seed(0, cores=4)
    net = LocalNet()
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 64, seed=1)
    for epoch in range(30):
        net.train()
        for x, y, box, has in loader:
            optimizer.zero_grad()
            loss(net(x), y, box, has).backward()
            optimizer.step()
    net.eval()
    with torch.no_grad():
        x = torch.stack([valid[i][0]
                         for i in range(len(valid))])
        scores, boxes = net(x)
    true = valid.photos.labels
    acc = (scores.argmax(dim=1) == true).float().mean()
    has = valid.counts > 0
    over = iou(boxes[has], valid.boxes[has]).diagonal()
    n = valid.counts[has]
    groups = [("1", n == 1), ("2 to 3", (n >= 2) & (n <= 3)),
              ("4 or +", n >= 4), ("all", n > 0)]
    for name, group in groups:
        s = over[group]
        good = (s > 0.5).float().mean()
        print(f"{target:8} {name:7} {len(s):5} {s.mean():10.3f}"
              f" {good:10.1%} {acc:7.1%}")
    torch.save(net.state_dict(), f"local_{target}.pt")
