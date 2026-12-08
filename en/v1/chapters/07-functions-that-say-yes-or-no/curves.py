import matplotlib.pyplot as plt

from sigmoid import step, sigmoid

zs = []
for i in range(-60, 61):
    zs.append(i / 10)

plt.figure(figsize=(6, 5))
plt.subplot(2, 1, 1)
steps = []
sigmoids = []
for z in zs:
    steps.append(step(z))
    sigmoids.append(sigmoid(z))
plt.step(zs, steps, where="post", linestyle="--",
         label="step")
plt.plot(zs, sigmoids, label="sigmoid")
plt.ylabel("output")
plt.legend()

plt.subplot(2, 1, 2)
for a, style in [(0.5, ":"), (1, "-"), (3, "--")]:
    ys = []
    for z in zs:
        ys.append(sigmoid(a * z))
    plt.plot(zs, ys, linestyle=style, label=f"a = {a}")
plt.xlabel("z")
plt.ylabel("sigmoid(a z)")
plt.legend()
plt.savefig("sigmoide.png", dpi=300, bbox_inches="tight")
print(len(zs), "values of z, from", zs[0], "to", zs[-1])
