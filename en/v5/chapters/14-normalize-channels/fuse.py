import torch
from torch import nn

from leaf.dataset import Leaves
from leaf.resnet import small_resnet
from leaf.train import batches

net = small_resnet(3)
net.load_state_dict(torch.load("resnet_bn.pt"))
net.eval()
conv, bn = net[0][0], net[0][1]

scale = bn.weight / torch.sqrt(bn.running_var + bn.eps)
fused = nn.Conv2d(3, 16, 3, 2, 1)
with torch.no_grad():
    weight = conv.weight * scale.view(16, 1, 1, 1)
    fused.weight.copy_(weight)
    fused.bias.copy_(bn.bias - bn.running_mean * scale)

x, _ = next(iter(batches(Leaves("validation"), 64)))
with torch.no_grad():
    difference = (net[0](x) - fused(x)).abs().max().item()
print(f"conv + BN against the fused conv: {difference:.1e}")
