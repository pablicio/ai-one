import torch

from reader.load import reader, probabilities
from reader.data import MNIST, CardBoxes

model = reader()
sets = {"MNIST, test": MNIST("test"),
        "cards, validation": CardBoxes("validation")}
for name, data in sets.items():
    y = data.labels
    p = probabilities(model, data.images)
    predicted = p.argmax(dim=1)
    print(f"{name}: {(predicted == y).float().mean():.2%}"
          f" of {len(y):,}")

# the cards' confusion matrix: row = was, column = read
matrix = torch.zeros(10, 10, dtype=torch.long)
for was, read in zip(y, predicted):
    matrix[was, read] += 1
print()
print("was/read" + "".join(f"{d:5}" for d in range(10)))
for d in range(10):
    row = "".join(f"{v:5}" for v in matrix[d].tolist())
    accuracy = matrix[d, d] / matrix[d].sum()
    print(f"{d:7}{row}   {accuracy:6.1%}")
