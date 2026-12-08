import numpy as np
import torch
import torch.nn.functional as F

from leaf.convolution import correlate, gradients

rng = np.random.default_rng(0)
x = rng.normal(size=(6, 6))
k = rng.normal(size=(3, 3))
g = rng.normal(size=(4, 4))         # dL/dY, drawn

d_kernel, d_input = gradients(x, k, g)

xt = torch.tensor(x, requires_grad=True)
kt = torch.tensor(k, requires_grad=True)
y = F.conv2d(xt[None, None], kt[None, None])[0, 0]
(y * torch.tensor(g)).sum().backward()   # L = sum of Y · g

print("Y by hand = Y from PyTorch:",
      np.allclose(correlate(x, k), y.detach().numpy()))
print(f"dL/dK: {d_kernel.shape}, difference"
      f" {np.abs(d_kernel - kt.grad.numpy()).max():.1e}")
print(f"dL/dX: {d_input.shape}, difference"
      f" {np.abs(d_input - xt.grad.numpy()).max():.1e}")
