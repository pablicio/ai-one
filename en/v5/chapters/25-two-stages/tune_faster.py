import torch

from leaf.two_stage import fine_tune, ap_by_type, detect
from leaf.two_stage import examples, faster
from leaf.train import set_seed
from leaf.yolo import TYPES

train, valid = examples("train"), examples("validation")
true = [torch.cat([a["boxes"], a["labels"][:, None] - 1], 1)
        for _, a in valid]
for side in (256, 512):
    print(f"--- photos resized to {side} pixels")
    set_seed(0, cores=4)
    net = faster(side)
    fine_tune(net, train, epochs=2)
    detections = [detect(net, x) for x, _ in valid]
    aps = ap_by_type(detections, true)
    print("  ".join(f"{t[:5]} {a:.3f}"
                    for t, a in zip(TYPES, aps)))
    print(f"mAP at IoU 0.5: {sum(aps) / len(aps):.3f}")
    torch.save(net.state_dict(), f"faster_{side}.pt")
