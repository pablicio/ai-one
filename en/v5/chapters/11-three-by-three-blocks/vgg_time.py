import time

import torch

from leaf.networks import vgg

torch.set_num_threads(4)
x = torch.zeros(1, 3, 128, 128)
for n in (1, 2, 3):
    net = vgg(n).eval()
    with torch.no_grad():
        net(x)                   # the first one is slower
        times = []
        for _ in range(20):
            start = time.perf_counter()
            net(x)
            times.append(time.perf_counter() - start)
    ms = min(times) * 1000
    print(f"{4 * n:2} convolutions: {ms:5.1f} ms per photo")
