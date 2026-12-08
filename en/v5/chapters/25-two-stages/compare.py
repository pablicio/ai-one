import torch

from leaf.two_stage import ap_by_type, detect, examples
from leaf.two_stage import faster
from leaf.yolo import TYPES, Grid, MiniYolo
from leaf.yolo import detect as detect_yolo

anchors = torch.load("anchors.pt")
grid = Grid("validation", anchors)
yolo = MiniYolo(anchors)
yolo.load_state_dict(torch.load("yolo.pt"))
yolo.eval()
net = faster(512)
net.load_state_dict(torch.load("faster_512.pt"))
valid = examples("validation")

dets_yolo = [detect_yolo(yolo, grid[i][0])
             for i in range(len(grid))]
dets_faster = [detect(net, x) for x, _ in valid]
ap_yolo = ap_by_type(dets_yolo, grid.boxes)
ap_faster = ap_by_type(dets_faster, grid.boxes)
print("type             mini-YOLO  Faster R-CNN")
for t, a, b in zip(TYPES, ap_yolo, ap_faster):
    print(f"{t:15} {a:10.3f} {b:13.3f}")
print(f"{'mAP':15} {sum(ap_yolo) / 5:10.3f}"
      f" {sum(ap_faster) / 5:13.3f}")
n_yolo = sum(p.numel() for p in yolo.parameters())
n_faster = sum(p.numel() for p in net.parameters())
print(f"parameters: {n_yolo:,} against {n_faster:,}")
