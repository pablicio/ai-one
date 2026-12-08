import matplotlib.pyplot as plt
import torch

from leaf.detection import Windows, decode, nms
from leaf.detection import average_precision, window_net

valid = Windows("validation")
net = window_net()
net.load_state_dict(torch.load("windows.pt"))
net.eval()
raw, filtered = [], []
with torch.no_grad():
    for i in range(len(valid)):
        boxes, scores = decode(net(valid[i][0][None])[0],
                               threshold=0.05)
        raw.append((boxes, scores))
        k = nms(boxes, scores, 0.3)
        filtered.append((boxes[k], scores[k]))
n_raw = sum(len(c) for c, _ in raw)
n_filtered = sum(len(c) for c, _ in filtered)
n_lesions = sum(len(c) for c in valid.boxes)
print(f"{len(valid)} photos, {n_lesions} lesions; {n_raw}"
      f" boxes before NMS, {n_filtered} after")
fig, ax = plt.subplots(figsize=(5, 3.4))
for name, dets in (("without NMS", raw),
                   ("with NMS", filtered)):
    for threshold in (0.3, 0.5, 0.7):
        ap, precision, recall = average_precision(
            dets, valid.boxes, threshold)
        print(f"{name:11} AP at IoU {threshold}: {ap:.3f}")
        if threshold == 0.5:
            ax.plot(recall, precision, label=name)
ax.set_xlabel("recall")
ax.set_ylabel("precision")
ax.legend()
fig.tight_layout()
fig.savefig("pr.png", dpi=300)
