import torch

from leaf.detection import average_precision
from leaf.yolo import TYPES, Grid, MiniYolo, detect

anchors = torch.load("anchors.pt")
valid = Grid("validation", anchors)
net = MiniYolo(anchors)
net.load_state_dict(torch.load("yolo.pt"))
net.eval()
detections = [detect(net, valid[i][0])
              for i in range(len(valid))]

print("type           lesions     AP  max recall")
aps = []
for t, name in enumerate(TYPES):
    dets = [(c[k == t], n[k == t]) for c, n, k in detections]
    true = [c[c[:, 4] == t, :4] for c in valid.boxes]
    ap, _, recall = average_precision(dets, true, 0.5)
    aps.append(ap)
    n = sum(len(c) for c in true)
    print(f"{name:14} {n:7} {ap:6.3f} {recall[-1]:11.3f}")
print(f"mAP at IoU 0.5: {sum(aps) / len(aps):.3f}")

# count rust pustules, photo by photo
real, counted = [], []
for (c, n, k), true in zip(detections, valid.boxes):
    real.append((true[:, 4] == 0).sum().item())
    counted.append(((k == 0) & (n > 0.3)).sum().item())
real, counted = torch.tensor(real), torch.tensor(counted)
with_ = real > 0
err = (counted[with_] - real[with_]).abs().float()
print(f"\nphotos with rust: {with_.sum()}; pustules per photo:"
      f" {real[with_].float().mean():.1f}")
print(f"mean count error: {err.mean():.2f} pustule;"
      f" exact count on {(err == 0).float().mean():.0%}")
