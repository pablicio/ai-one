import matplotlib.pyplot as plt

# frevo purchases (x-axis) and rock purchases (y-axis)
customers = [("Ms. Lindalva", (3, 0), "-"),
             ("Beto", (15, 0), "--"),
             ("Jorge", (1, 1), ":"),
             ("Rafael", (0, 12), "-.")]

plt.figure(figsize=(5.5, 5.5))
for name, tip, style in customers:
    plt.annotate("", xy=tip, xytext=(0, 0),
                 arrowprops={"arrowstyle": "->",
                             "linestyle": style})
    plt.text(tip[0] + 0.3, tip[1] + 0.3, name)
plt.xlim(-1, 17)
plt.ylim(-1, 14)
plt.xlabel("frevo records")
plt.ylabel("rock records")
plt.savefig("angulos.png", dpi=300, bbox_inches="tight")
