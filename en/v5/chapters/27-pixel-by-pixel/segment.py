import torch
from torch import nn

from leaf.train import set_seed, batches
from leaf.unet import PIXEL_CLASSES, Masks, UNet
from leaf.unet import soft_dice, metrics

train, valid = Masks("train"), Masks("validation")
print("pixels of each class in training:",
      (torch.bincount(train.masks.flatten()) /
       train.masks.numel()).numpy().round(4))
for skips in (False, True):
    set_seed(0, cores=4)
    net = UNet(skips=skips)
    optimizer = torch.optim.Adam(net.parameters(), lr=1e-3)
    loader = batches(train, 16, seed=1)
    for epoch in range(8):
        net.train()
        for x, m in loader:
            optimizer.zero_grad()
            scores = net(x)
            loss = nn.functional.cross_entropy(scores, m) \
                + soft_dice(scores, m)
            loss.backward()
            optimizer.step()
    net.eval()
    with torch.no_grad():
        predicted = torch.cat([net(x).argmax(dim=1)
                              for x, _ in batches(valid, 32)])
    dice, iou = metrics(predicted, valid.masks)
    name = "U-Net" if skips else "no skips"
    n = sum(p.numel() for p in net.parameters())
    print(f"\n{name}: {n:,} parameters")
    for c, d, i in zip(PIXEL_CLASSES, dice, iou):
        print(f"  {c:11} Dice {d:.3f}  IoU {i:.3f}")
    torch.save(net.state_dict(),
               "unet.pt" if skips else "no_skips.pt")
