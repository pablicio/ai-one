import matplotlib.pyplot as plt

from reader.load import reader, probabilities
from reader.data import CardBoxes

valid = CardBoxes("validation")
p = probabilities(reader(), valid.images)
confidence, predicted = p.max(dim=1)
errors = (predicted != valid.labels).nonzero().flatten()
worst = errors[confidence[errors].argsort(descending=True)][:12]

print("application question  box  was  read  confidence")
fig, axes = plt.subplots(2, 6, figsize=(9, 3.6))
for ax, i in zip(axes.flat, worst.tolist()):
    app, q, k = (int(v) for v in valid.origin[i])
    was, read = valid.labels[i].item(), predicted[i].item()
    print(f"{app:11} {q + 1:8} {k + 1:4} {was:4} {read:5}"
          f" {confidence[i]:11.1%}")
    ax.imshow(valid.images[i], cmap="gray_r")
    ax.set_title(f"was {was}, read {read}", fontsize=9)
    ax.axis("off")
fig.tight_layout()
fig.savefig("galeria.png", dpi=300)

# and Valentina's card, application 31877
print()
print("the errors on Valentina's card:")
for i in errors.tolist():
    app, q, k = (int(v) for v in valid.origin[i])
    if app == 31_877:
        was, read = valid.labels[i].item(), predicted[i].item()
        print(f"  question {q + 1}, box {k + 1}: was {was},"
              f" read {read}, with {confidence[i]:.1%}")
