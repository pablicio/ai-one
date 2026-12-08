"""The policies the bank compares, on the out-of-time test."""
import numpy as np

from in_production import model, scores
from jussara_rule import jussara_rules
from risk.champion import FINAL_COLUMNS, champion
from risk.data import seal, table, train_valid
from risk.purpose import with_debt
from risk.profit import gain


def validation_cutoff():
    """The cutoff of highest profit, chosen without looking at the test."""
    unlocked, _ = seal(with_debt(table()))
    train, valid = train_valid(unlocked)
    m = champion().fit(train[FINAL_COLUMNS], train["target"])
    score = m.predict_proba(valid[FINAL_COLUMNS])[:, 1]
    values = gain(valid)
    cuts = np.arange(0.04, 0.40, 0.01).round(2)
    profits = [values[score < c].sum() for c in cuts]
    return float(cuts[int(np.argmax(profits))])


def policies():
    """The test, the gains and who each policy approves."""
    _, test = seal(with_debt(table()))
    score = scores(model(), test)
    jussara = jussara_rules(test).all(axis=1).to_numpy()
    rank = score.argsort().argsort()
    same = rank < jussara.mean() * len(score)
    cut = validation_cutoff()
    return test, gain(test), {
        "Jussara's rule": jussara,
        "model, same approval": same,
        f"model, cutoff of {cut:.2f}": score < cut,
        "approve everyone": np.ones(len(score), dtype=bool)}
