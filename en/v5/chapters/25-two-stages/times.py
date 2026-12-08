import time

import torch

from leaf.two_stage import faster
from leaf.yolo import MiniYolo

torch.set_num_threads(1)
photo = torch.rand(3, 256, 256)
yolo = MiniYolo(torch.load("anchors.pt")).eval()
net = faster(512).eval()


def measure(func, times=20):
    with torch.no_grad():
        for _ in range(3):
            func()
        start = time.perf_counter()
        for _ in range(times):
            func()
    return (time.perf_counter() - start) / times * 1000


one = measure(lambda: yolo(photo[None]))
two = measure(lambda: net([photo]))
print(f"mini-YOLO:    {one:5.0f} ms")
print(f"Faster R-CNN: {two:5.0f} ms")
