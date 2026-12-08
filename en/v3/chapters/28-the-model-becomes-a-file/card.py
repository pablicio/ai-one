import hashlib
import textwrap
from pathlib import Path

import skops.io as sio
from sklearn.metrics import roc_auc_score

from risk.champion import KNOBS, FINAL_COLUMNS, champion
from risk.data import seal, table, train_valid
from risk.purpose import with_debt

VERSION = "1.0.0"
path = Path("models") / f"champion-{VERSION}.skops"
trusted = sio.get_untrusted_types(file=path)
model = sio.load(path, trusted=trusted)
unlocked, test = seal(with_debt(table()))
train, valid = train_valid(unlocked)
X = FINAL_COLUMNS


def auc(m, t):
    score = m.predict_proba(t[X])[:, 1]
    return roc_auc_score(t["target"], score)


# validation measures the same model trained only on the past
train_only = champion().fit(train[X], train["target"])
scores = model.predict_proba(test[X])[:, 1].round(6)
digest = hashlib.sha256(scores.tobytes()).hexdigest()[:16]
start = unlocked["origination_date"].min().date()
end = unlocked["origination_date"].max().date()
knobs = ", ".join(f"{k}={v}" for k, v in KNOBS.items())
knobs = textwrap.fill(f"Knobs: {knobs}.", 63)
columns = textwrap.fill(f"Columns: {', '.join(X)}.", 63)

card = f"""# Model card: champion {VERSION}

Use: rank credit applications by the risk of reaching
90 days past due in 12 months. Does not decide alone: near-miss
refusals get a second reading (decision of 5/4/2027). Does not
detect fraud (separate anomaly queue).

Data: {len(unlocked):,} loans originated from {start} to
{end}; {unlocked['target'].mean():.1%} reached 90 days.
Model: boosting of one-level trees.
{knobs}
{columns}

AUC on validation (Jul–Nov/2025):  {auc(train_only, valid):.3f}
AUC on test (Dec/2025–Mar/2026): {auc(model, test):.3f}

Known limits: uses declared revenue (whoever declares
less looks riskier); approves from 55% to 67% depending on
region; knows nothing of what changed after November 2025.
Digest of the scores on test: {digest}
"""
(Path("models") / f"card-{VERSION}.md").write_text(
    card, encoding="utf-8")
print(card)
