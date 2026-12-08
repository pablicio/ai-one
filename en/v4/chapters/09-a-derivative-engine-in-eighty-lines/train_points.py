import random

import matplotlib.pyplot as plt
import numpy as np

from engine.net import Net
from points import points

random.seed(1)
xs, ys = points()
net = Net([2, 8, 1])
print(f"{len(net.parameters())} parameters, {len(xs)} points")

for step in range(1, 201):
    outputs = [net(x) for x in xs]
    # loss: the mean of (label − tanh(output))²
    loss = sum((y - s.tanh()) ** 2
               for y, s in zip(ys, outputs)) * (1 / len(xs))
    for p in net.parameters():
        p.grad = 0.0                   # zero before differentiating
    loss.backward()
    for p in net.parameters():
        p.data -= 0.2 * p.grad         # one descent step
    if step % 40 == 0:
        accuracy = sum((s.data > 0) == (y > 0)
                       for s, y in zip(outputs, ys)) / len(ys)
        print(f"step {step:3}: loss {loss.data:.4f},"
              f" accuracy {accuracy:.0%}")

# the boundary: the network's output on a grid of points
t = np.linspace(-1, 1, 41)
score = np.array([[net([a, b]).data for a in t] for b in t])
fig, ax = plt.subplots(figsize=(4, 4))
ax.contourf(t, t, score > 0, alpha=0.3, cmap="coolwarm")
P = np.array(xs)
ax.scatter(P[:, 0], P[:, 1], c=ys, cmap="coolwarm", s=18)
ax.set_aspect("equal")
fig.tight_layout()
fig.savefig("fronteira.png", dpi=400)
