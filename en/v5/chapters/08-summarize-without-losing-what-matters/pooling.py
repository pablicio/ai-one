import torch
import torch.nn.functional as F

x = torch.tensor([[1., 3., 2., 0.],
                  [4., 6., 1., 1.],
                  [0., 2., 5., 7.],
                  [1., 1., 3., 2.]], requires_grad=True)
largest = F.max_pool2d(x[None, None], 2)[0, 0]
mean = F.avg_pool2d(x[None, None], 2)[0, 0]
print("max of each 2×2 block:")
print(largest.detach())
print("mean of each 2×2 block:")
print(mean.detach())

largest.sum().backward()       # the gradient of each output is 1
print("max gradient, back on the input:")
print(x.grad)
