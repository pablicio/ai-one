from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier

from jussara_rule import jussara_rules
from risk.data import table, train_valid
from risk.models import NUMERIC

train, valid = train_valid(table())
tree = DecisionTreeClassifier(min_samples_leaf=200,
                              random_state=0)
tree.fit(train[NUMERIC], train["target"])
score = tree.predict_proba(valid[NUMERIC])[:, 1]
auc = roc_auc_score(valid["target"], score)
print(f"leaves: {tree.get_n_leaves()}, AUC: {auc:.3f}")


def approve_the_best(fraction):
    """Approves the lowest-risk fraction according to the tree."""
    return score.argsort().argsort() < fraction * len(score)


target = valid["target"].to_numpy()
rule = jussara_rules(valid).all(axis=1).to_numpy()
print()
print("                  approves  reach 90 days")
same = approve_the_best(rule.mean())
for name, approve in [("Jussara's rule", rule),
                      ("tree", same),
                      ("tree", approve_the_best(0.60))]:
    rate = target[approve].mean()
    print(f"{name:16} {approve.mean():8.0%} {rate:17.1%}")

common = (rule & same).sum()
print(f"\napproved by both: {common:,} of {rule.sum():,}")
