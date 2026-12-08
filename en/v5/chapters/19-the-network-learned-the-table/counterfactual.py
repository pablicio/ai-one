import torch

from leaf.dataset import CLASSES
from leaf.backgrounds import KINDS, SwappedBackground
from leaf.networks import global_net
from leaf.train import batches, predict

RUST = CLASSES.index("rust")
HEALTHY = CLASSES.index("healthy")
photos = {kind: SwappedBackground("validation", kind)
          for kind in KINDS}
print("network       background  accuracy  healthy  become rust")
for name in ("usual", "hue", "hue_bg"):
    net = global_net()
    net.load_state_dict(torch.load(f"{name}.pt"))
    for kind in KINDS:
        predicted, true = predict(net, batches(photos[kind], 256))
        healthies = predicted[true == HEALTHY]
        healthy = (healthies == HEALTHY).float().mean()
        acc = (predicted == true).float().mean()
        rust = (predicted == RUST).sum()
        print(f"{name:13} {kind:8} {acc:7.1%} {healthy:6.0%}"
              f" {rust:7} of {len(true)}")
