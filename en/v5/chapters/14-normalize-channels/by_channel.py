import torch
from torch import nn

torch.manual_seed(0)
scale = torch.tensor([1.0, 4.0, 0.5]).view(1, 3, 1, 1)
center = torch.tensor([2.0, -3.0, 10.0]).view(1, 3, 1, 1)
x = torch.randn(8, 3, 5, 5) * scale + center  # 8 photos

rows = x.transpose(0, 1).reshape(3, -1)  # channel per row
print("channel matrix:", tuple(rows.shape))
mean = rows.mean(dim=1)
var = rows.var(dim=1, unbiased=False)
print("mean:    ", mean.numpy().round(3))
print("variance:", var.numpy().round(3))

xn = (x - mean.view(1, 3, 1, 1)) / torch.sqrt(
    var.view(1, 3, 1, 1) + 1e-5)
bn = nn.BatchNorm2d(3)
difference = (bn(x) - xn).abs().max()
print(f"difference from BatchNorm2d: {difference:.1e}")
print("running mean:    ", bn.running_mean.numpy().round(3))
print("running variance:", bn.running_var.numpy().round(3))
