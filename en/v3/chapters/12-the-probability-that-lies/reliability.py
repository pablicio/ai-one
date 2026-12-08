import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.pipeline import Pipeline

from risk.data import table, train_valid
from risk.models import COLUMNS, logistic, preparation

BANDS = [0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 1]


def balanced():
    """The logistic with 'balanced' classes, as in Atlanta."""
    weights = LogisticRegression(max_iter=5_000,
                                 class_weight="balanced")
    return Pipeline([("prepare", preparation()),
                     ("model", weights)])


def by_band(p, y):
    band = pd.cut(p, BANDS)
    table = pd.DataFrame({"predicted": p, "actual": y})
    groups = table.groupby(band, observed=True)
    return groups.agg(predicted=("predicted", "mean"),
                      actual=("actual", "mean"),
                      n=("actual", "size"))


if __name__ == "__main__":
    train, valid = train_valid(table())
    y = valid["target"].to_numpy()
    for name, model in [("logistic", logistic()),
                        ("balanced", balanced())]:
        model.fit(train[COLUMNS], train["target"])
        p = model.predict_proba(valid[COLUMNS])[:, 1]
        print(f"{name}: AUC {roc_auc_score(y, p):.3f},"
              f" Brier {brier_score_loss(y, p):.4f},"
              f" predicted mean {p.mean():.1%}")
        print(by_band(p, y).round(3).to_string())
        print()
