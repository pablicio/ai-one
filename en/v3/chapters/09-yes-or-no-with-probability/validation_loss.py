import numpy as np
from sklearn.metrics import log_loss

from first_model import FINANCIAL, first_model
from risk.data import table, train_valid

train, valid = train_valid(table())
model = first_model(train)
p = model.predict_proba(valid[FINANCIAL])[:, 1]
rate = train["target"].mean()
guess = np.full(len(valid), rate)
print(f"training base rate: {rate:.3f}")
y = valid["target"]
print(f"log loss, guessing the rate: {log_loss(y, guess):.4f}")
print(f"log loss, first model:       {log_loss(y, p):.4f}")
