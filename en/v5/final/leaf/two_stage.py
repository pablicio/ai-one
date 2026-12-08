"""torchvision's Faster R-CNN, fine-tuned to the lesions."""
import torch
from torchvision.models.detection import (
    FasterRCNN_MobileNet_V3_Large_FPN_Weights,
    fasterrcnn_mobilenet_v3_large_fpn)
from torchvision.models.detection.faster_rcnn import (
    FastRCNNPredictor)

from leaf.dataset import Leaves
from leaf.detection import average_precision
from leaf.yolo import TYPES, boxes_with_type


def examples(which):
    """(photo from 0 to 1, target) in torchvision's format; label
    0 is the background, and the diseases go from 1 to 5."""
    photos = Leaves(which, side=256)
    all_of_them = boxes_with_type()
    lst = []
    for i, row in enumerate(photos.rows):
        c = all_of_them.get(row["photo"], torch.zeros(0, 5))
        target = {"boxes": c[:, :4].clone(),
                  "labels": c[:, 4].long() + 1}
        lst.append((photos.images[i].float() / 255, target))
    return lst


def faster(side):
    """COCO weights; the photo is resized to `side`; the last
    layer now has the 5 diseases and the background."""
    weights = FasterRCNN_MobileNet_V3_Large_FPN_Weights.COCO_V1
    net = fasterrcnn_mobilenet_v3_large_fpn(
        weights=weights, min_size=side, max_size=side)
    head = net.roi_heads.box_predictor
    inp = head.cls_score.in_features
    net.roi_heads.box_predictor = FastRCNNPredictor(
        inp, len(TYPES) + 1)
    net.roi_heads.score_thresh = 0.01      # AP wants the curve
    net.roi_heads.detections_per_img = 200
    return net


def fine_tune(net, data, epochs, rate=0.005, batch=4):
    """SGD with warmup on the first 100 steps."""
    params = [p for p in net.parameters() if p.requires_grad]
    optimizer = torch.optim.SGD(params, lr=rate, momentum=0.9,
                                weight_decay=1e-4)
    rng = torch.Generator().manual_seed(1)
    step = 0
    for epoch in range(epochs):
        net.train()
        order = torch.randperm(len(data), generator=rng)
        total = 0.0
        for k in range(0, len(data), batch):
            group = [data[i] for i in order[k:k + batch]]
            # batch of only healthy leaves: undefined loss
            if all(len(a["boxes"]) == 0 for _, a in group):
                continue
            for g in optimizer.param_groups:
                g["lr"] = rate * min(1.0, (step + 1) / 100)
            losses = net([x for x, _ in group],
                         [a for _, a in group])
            soma = sum(losses.values())
            optimizer.zero_grad()
            soma.backward()
            optimizer.step()
            total += soma.item()
            step += 1
        print(f"epoch {epoch + 1}: summed loss {total:.1f}")


@torch.no_grad()
def detect(net, x):
    """Boxes, scores and types (0 to 4) of a photo."""
    net.eval()
    out = net([x])[0]
    return out["boxes"], out["scores"], out["labels"] - 1


def ap_by_type(detections, true, iou_threshold=0.5):
    """The AP of each type. detections: per photo, (boxes, scores,
    types); true: per photo, tensor K × 5 (corners and type)."""
    aps = []
    for t in range(len(TYPES)):
        dets = [(c[k == t], n[k == t])
                for c, n, k in detections]
        truth = [c[c[:, 4] == t, :4] for c in true]
        ap, _, _ = average_precision(dets, truth, iou_threshold)
        aps.append(ap)
    return aps
