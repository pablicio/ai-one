import torch

from leaf.dataset import Leaves
from leaf.yolo import boxes_with_type, shape_iou, kmeans

all_of_them = boxes_with_type()
train = Leaves("train", side=32)   # only the rows matter
boxes = [all_of_them[f["photo"]] for f in train.rows
         if f["photo"] in all_of_them]
shapes = torch.cat([c[:, 2:4] - c[:, :2] for c in boxes])
print(f"{len(shapes)} lesions in training")
for k in (1, 2, 3, 5):
    anchors = kmeans(shapes, k)
    best = shape_iou(shapes, anchors).max(dim=1).values
    lst = ", ".join(f"{w:.0f}×{h:.0f}" for w, h in anchors)
    print(f"k = {k}: mean IoU {best.mean():.3f}"
          f"  anchors {lst}")
torch.save(kmeans(shapes, 3), "anchors.pt")
