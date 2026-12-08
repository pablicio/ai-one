import time

import torch

from leaf.yolo import MiniYolo

torch.set_num_threads(1)          # like a modest phone
net = MiniYolo(torch.load("anchors.pt"))
net.load_state_dict(torch.load("yolo.pt"))
net.eval()
x = torch.randn(1, 3, 256, 256)
with torch.no_grad():
    for _ in range(5):                 # warmup
        net(x)
    start = time.perf_counter()
    for _ in range(50):
        net(x)
elapsed = (time.perf_counter() - start) / 50
print(f"one photo: {elapsed * 1000:.0f} ms,"
      " on one notebook core")
