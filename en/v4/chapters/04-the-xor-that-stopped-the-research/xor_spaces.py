import matplotlib.pyplot as plt
import numpy as np

from xor_by_hand import net

points = [(0, 0), (0, 1), (1, 0), (1, 1)]
color = {0: "tab:blue", 1: "tab:red"}
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.8))
t = np.linspace(-0.3, 1.3, 2)
for x1, x2 in points:
    h1, h2, s = net(x1, x2)
    a.scatter(x1, x2, s=120, color=color[s], zorder=3)
    b.scatter(h1, h2, s=120, color=color[s], zorder=3)
a.plot(t, 0.5 - t, "--", color="gray")    # the wall of h1
a.plot(t, 1.5 - t, "--", color="gray")    # the wall of h2
b.plot(t, t - 0.5, "--", color="black")   # the wall of the output
for ax, name in [(a, "x"), (b, "h")]:
    ax.set_xlim(-0.3, 1.3)
    ax.set_ylim(-0.3, 1.3)
    ax.set_xlabel(f"{name}1")
    ax.set_ylabel(f"{name}2")
    ax.set_aspect("equal")
a.set_title("the inputs")
b.set_title("after the hidden layer")
fig.tight_layout()
fig.savefig("xor.png", dpi=300)
