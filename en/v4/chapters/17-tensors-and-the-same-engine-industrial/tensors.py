import numpy as np
import torch

a = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print(a.dtype, a.shape, a.device)
print(a @ a)                          # the same @ as NumPy
print(a.sum(dim=0), a.mean())         # dim in place of axis

x = np.arange(4.0)
t = torch.from_numpy(x)               # shares the memory
t[0] = 99.0
print(x, t.dtype)
