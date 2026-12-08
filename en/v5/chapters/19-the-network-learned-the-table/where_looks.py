import numpy as np
import torch
from PIL import Image

from leaf.dataset import FOLDER, Leaves
from leaf.look import gradcam
from leaf.networks import global_net
from leaf.train import batches

valid = Leaves("validation")
masks = []
for row in valid.rows:
    name = f"{int(row['photo']):06d}.png"
    m = Image.open(FOLDER / "masks" / name)
    m = m.resize((128, 128), Image.NEAREST)
    masks.append(np.array(m))
masks = torch.from_numpy(np.stack(masks))
leaf, lesion = masks > 0, masks == 2
sick = lesion.flatten(1).any(dim=1)       # photos with a lesion
print(f"mean area: leaf {leaf.float().mean():.0%},"
      f" lesion {lesion[sick].float().mean():.1%}")
print("network       look on the leaf  on the lesion")
for name in ("usual", "hue", "hue_bg"):
    net = global_net()
    net.load_state_dict(torch.load(f"{name}.pt"))
    cams = torch.cat([gradcam(net, net[10], x)
                      for x, _ in batches(valid, 64)])
    total = cams.sum(dim=(1, 2))
    on_leaf = (cams * leaf).sum(dim=(1, 2)) / total
    on_lesion = (cams * lesion).sum(dim=(1, 2)) / total
    print(f"{name:13} {on_leaf.mean():14.0%}"
          f" {on_lesion[sick].mean():9.0%}")
