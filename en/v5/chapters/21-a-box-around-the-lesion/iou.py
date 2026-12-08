import torch
from torchvision.ops import box_iou

from leaf.boxes import from_mask, from_set, iou
from leaf.boxes import to_corners, to_center

a = torch.tensor([[10.0, 10, 50, 40]])     # x0, y0, x1, y1
b = torch.tensor([[30.0, 20, 70, 60], [60.0, 50, 90, 80]])
print("a in center:", to_center(a).tolist())
print("and back:", to_corners(to_center(a)).tolist())
print("IoU by hand:      ", iou(a, b).numpy().round(4))
print("IoU torchvision:", box_iou(a, b).numpy().round(4))

boxes = from_set()
photo = "1"
print(f"\nphoto {photo}: {len(boxes[photo])} lesions"
      " in boxes.csv")
mask = from_mask(photo)
print("mask boxes equal to the csv ones:",
      torch.equal(mask, boxes[photo]))
m = iou(boxes[photo], boxes[photo])
print("IoU among photo 1's lesions:")
print(m.numpy().round(2))
