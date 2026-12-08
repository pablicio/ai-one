import numpy as np
import torch
from scipy import ndimage

from leaf.boxes import from_set
from leaf.train import batches
from leaf.unet import Masks, UNet

valid = Masks("validation")
net = UNet()
net.load_state_dict(torch.load("unet.pt"))
net.eval()
with torch.no_grad():
    predicted = torch.cat([net(x).argmax(dim=1)
                           for x, _ in batches(valid, 32)])
true_n, counted = [], []
for p, m in zip(predicted.numpy(), valid.masks.numpy()):
    true_n.append(ndimage.label(m == 2)[1])        # components
    counted.append(ndimage.label(p == 2)[1])
true_n, counted = np.array(true_n), np.array(counted)
boxes = from_set()
drawn = np.array([len(boxes.get(f["photo"], []))
                  for f in valid.photos.rows])
sick = true_n > 0
merged = (drawn > true_n)[sick].mean()
mean = drawn[sick].mean()
print(f"lesions drawn per photo: {mean:.1f};"
      f" photos with merged lesions: {merged:.0%}")
error = np.abs(counted - true_n)[sick]
print(f"photos with lesion: {sick.sum()};"
      f" blotches per photo: {true_n[sick].mean():.1f}")
print(f"mean count error: {error.mean():.2f};"
      f" exact count on {(error == 0).mean():.0%}")
print(f"healthy photos with some predicted blotch:"
      f" {(counted[~sick] > 0).sum()}"
      f" of {(~sick).sum()}")
