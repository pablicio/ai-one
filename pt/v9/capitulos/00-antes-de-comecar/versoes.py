import sys

import diffusers
import matplotlib
import numpy
import PIL
import scipy
import soundfile
import torch
import torchvision
import transformers

print("Python", sys.version.split()[0])
for m in (numpy, scipy, matplotlib, PIL, soundfile, torch,
          torchvision, transformers, diffusers):
    print(f"{m.__name__:13s} {m.__version__}")
print("núcleos do PyTorch:", torch.get_num_threads())
