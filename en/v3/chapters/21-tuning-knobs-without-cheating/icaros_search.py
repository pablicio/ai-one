import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import ParameterSampler

from knobs import KNOBS, COL
from risk.data import seal, table, train_valid
from risk.purpose import with_debt
from risk.models import boosting

unlocked, test = seal(with_debt(table()))
train, valid = train_valid(unlocked)
target = valid["target"].to_numpy()

# a hundred combinations of knobs; keep the scores on validation
scores = []
for knobs in ParameterSampler(KNOBS, 100, random_state=1):
    model = boosting().set_params(**knobs)
    model.fit(train[COL], train["target"])
    scores.append(model.predict_proba(valid[COL])[:, 1])
whole = [roc_auc_score(target, n) for n in scores]

# Ícaro's way: choose looking at 500 loans
rng = np.random.default_rng(0)
print("sample  champion on 500  the same on validation")
for i in range(1, 9):
    s = rng.choice(len(target), size=500, replace=False)
    on_500 = [roc_auc_score(target[s], n[s]) for n in scores]
    c = int(np.argmax(on_500))
    print(f"{i:7} {on_500[c]:16.3f} {whole[c]:21.3f}")
print(f"\nthe best of the hundred on validation: {max(whole):.3f}")
