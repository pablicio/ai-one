import matplotlib.pyplot as plt

from catalog import read_catalog
from operations import mean

titles, vectors = read_catalog("catalog.csv")
# only energy (position 2) and acoustic (3) of each record
frevo = [vectors[0][2], vectors[0][3]]
choro = [vectors[3][2], vectors[3][3]]
mid = mean([frevo, choro])
print("frevo", frevo, "choro", choro, "mean", mid)

plt.figure(figsize=(5, 5))
for v, style, name in [(frevo, "-", "frevo"),
                       (choro, "--", "choro"),
                       (mid, ":", "mean")]:
    plt.annotate("", xy=v, xytext=(0, 0),
                 arrowprops={"arrowstyle": "->",
                             "linestyle": style})
    plt.text(v[0] + 0.02, v[1] + 0.02, name)
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.xlabel("energy")
plt.ylabel("acoustic")
plt.savefig("setas.png", dpi=300, bbox_inches="tight")
