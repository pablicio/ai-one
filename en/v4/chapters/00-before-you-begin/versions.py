import sys

import numpy
import torch
import torchvision

print("Python", sys.version.split()[0])
print("NumPy", numpy.__version__)
print("PyTorch", torch.__version__)
print("torchvision", torchvision.__version__)
print("cores used by PyTorch:", torch.get_num_threads())
