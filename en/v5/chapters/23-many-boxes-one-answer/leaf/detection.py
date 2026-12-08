"""Detection by windows: targets, network, decode, NMS, AP."""
import torch
from torch import nn
from torch.utils.data import Dataset

from leaf.boxes import from_set, iou
from leaf.dataset import Leaves

WINDOW, STRIDE, SIDE = 38, 8, 28     # 28 × 28 windows
CENTERS = torch.arange(SIDE) * STRIDE + WINDOW / 2


def encode(box, cx, cy):
    """A box (corners) as offsets from the window."""
    center = (box[:2] + box[2:]) / 2
    size = box[2:] - box[:2]
    window = torch.stack([cx, cy])
    return torch.cat([(center - window) / WINDOW,
                      torch.log(size / WINDOW)])


class Windows(Dataset):
    """256 photos and, for each window, whether there is a lesion
    with center less than one stride from its center, and the offsets."""

    def __init__(self, which):
        self.photos = Leaves(which, side=256)
        all_of_them = from_set()
        self.boxes, self.targets, self.offsets = [], [], []
        for row in self.photos.rows:
            c = all_of_them.get(row["photo"], torch.zeros(0, 4))
            target = torch.zeros(SIDE, SIDE)
            offset = torch.zeros(4, SIDE, SIDE)
            for box in c:
                cx, cy = (box[:2] + box[2:]) / 2
                near_x = (cx - CENTERS).abs() < STRIDE
                near_y = (cy - CENTERS).abs() < STRIDE
                for i in near_y.nonzero().flatten():
                    for j in near_x.nonzero().flatten():
                        target[i, j] = 1
                        offset[:, i, j] = encode(
                            box, CENTERS[j], CENTERS[i])
            self.boxes.append(c)
            self.targets.append(target)
            self.offsets.append(offset)

    def __len__(self):
        return len(self.photos)

    def __getitem__(self, i):
        return self.photos[i][0], self.targets[i], self.offsets[i]


def window_net():
    """Convolutions with no padding: a 38 × 38 window becomes 5
    numbers; the 256 photo, a 28 × 28 map."""
    return nn.Sequential(
        nn.Conv2d(3, 16, 3), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(64, 64, 3), nn.ReLU(),
        nn.Conv2d(64, 5, 1))       # score and 4 offsets


def loss(out, target, offset):
    """Binary cross-entropy on all windows; smooth L1 on the
    offsets of the windows with a lesion."""
    score = nn.functional.binary_cross_entropy_with_logits(
        out[:, 0], target)
    has = target > 0
    if not has.any():
        return score
    predicted = out[:, 1:].permute(0, 2, 3, 1)[has]
    true = offset.permute(0, 2, 3, 1)[has]
    return score + nn.functional.smooth_l1_loss(predicted, true)


def decode(out, threshold=0.5):
    """Boxes (corners, 256 pixels) and scores of the windows of a
    5 × 28 × 28 map whose probability passes the threshold."""
    p = torch.sigmoid(out[0])
    i, j = (p > threshold).nonzero(as_tuple=True)
    t = out[1:, i, j]
    cx = CENTERS[j] + t[0] * WINDOW
    cy = CENTERS[i] + t[1] * WINDOW
    half_w = WINDOW * t[2].exp() / 2
    half_h = WINDOW * t[3].exp() / 2
    boxes = torch.stack([cx - half_w, cy - half_h,
                         cx + half_w, cy + half_h], dim=1)
    return boxes, p[i, j]


def nms(boxes, scores, threshold):
    """Non-maximum suppression: keep the one with the highest score
    and erase the ones that overlap it with IoU above the threshold;
    repeat."""
    order = scores.argsort(descending=True)
    kept = []
    while len(order):
        best = order[0]
        kept.append(best)
        over = iou(boxes[best][None], boxes[order[1:]])[0]
        order = order[1:][over <= threshold]
    return torch.stack(kept) if kept else order


def average_precision(detections, true, iou_threshold=0.5):
    """AP of one class. detections: per photo, (boxes, scores);
    true: per photo, the boxes. Returns the AP and the precision
    and recall curves."""
    hits, scores = [], []
    for (boxes, score), truth in zip(detections, true):
        used = torch.zeros(len(truth), dtype=torch.bool)
        for k in score.argsort(descending=True):
            hit = False
            if len(truth):
                m = iou(boxes[k][None], truth)[0]
                m[used] = 0           # each true one once
                best = m.argmax()
                if m[best] >= iou_threshold:
                    used[best] = hit = True
            hits.append(hit)
            scores.append(score[k])
    order = torch.tensor(scores).argsort(descending=True)
    tp = torch.tensor(hits)[order].float().cumsum(dim=0)
    total = sum(len(c) for c in true)
    precision = tp / torch.arange(1, len(tp) + 1)
    recall = tp / total
    envelope = precision.flip(0).cummax(dim=0).values.flip(0)
    step = torch.diff(recall, prepend=torch.zeros(1))
    return (step * envelope).sum().item(), precision, recall
