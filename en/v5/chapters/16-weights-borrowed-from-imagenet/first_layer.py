import matplotlib.pyplot as plt

from leaf.borrowed import extractor

net = extractor()
filters = net[1].conv1.weight.detach()
print("first layer:", tuple(filters.shape))
fig, axes = plt.subplots(4, 16, figsize=(8, 2.2))
for ax, f in zip(axes.flat, filters):
    f = (f - f.min()) / (f.max() - f.min())      # to 0..1
    ax.imshow(f.permute(1, 2, 0))
    ax.axis("off")
fig.tight_layout(pad=0.2)
fig.savefig("filtros_imagenet.png", dpi=300)
