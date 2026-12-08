import time

import torch

from leaf.dataset import Leaves
from leaf.borrowed import extract, extractor
from leaf.train import set_seed

set_seed(0, cores=4)
net = extractor()
matrices = {}
for split in ("train", "validation"):
    start = time.time()
    x, y = extract(net, Leaves(split))
    matrices[split] = (x, y)
    seconds = time.time() - start
    print(f"{split:12} {tuple(x.shape)} in {seconds:.0f} s")
torch.save(matrices, "features.pt")
