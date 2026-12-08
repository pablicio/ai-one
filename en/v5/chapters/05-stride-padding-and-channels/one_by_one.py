import torch
from torch import nn

torch.manual_seed(0)
x = torch.randn(1, 16, 8, 8)              # 16 channels, 8 × 8
conv = nn.Conv2d(16, 4, kernel_size=1)    # 16 channels → 4
print("weights:", tuple(conv.weight.shape))

W = conv.weight[:, :, 0, 0]               # 4 × 16 matrix
pixel = x[0, :, 2, 5]                     # the vector of one pixel
print("conv 1×1 at pixel (2, 5):",
      conv(x)[0, :, 2, 5].detach().numpy().round(4))
print("W · pixel + b:          ",
      (W @ pixel + conv.bias).detach().numpy().round(4))
