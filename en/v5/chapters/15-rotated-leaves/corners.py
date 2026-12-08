import torch
from torchvision.transforms import v2

from leaf.dataset import Leaves
from leaf.networks import global_net
from leaf.train import accuracy, batches

net = global_net()
net.load_state_dict(torch.load("no.pt"))
for angle in (0, 45, 90, 180):
    def rotate(x, a=angle):
        return v2.functional.rotate(x, a)
    valid = Leaves("validation", transform=rotate)
    print(f"validation rotated {angle:3}°:"
          f" {accuracy(net, batches(valid, 256)):.1%}")
