from risk.data import table, train_valid


def gini(y):
    """The chance of being wrong drawing the label by the proportion."""
    p = y.mean()
    return 1 - p**2 - (1 - p) ** 2


def after_the_question(t, cutoff):
    """The average impurity of the two sides, weighted by size."""
    yes = t["burden"] <= cutoff
    sides = [t.loc[yes, "target"], t.loc[~yes, "target"]]
    return sum(len(s) / len(t) * gini(s) for s in sides)


train, _ = train_valid(table())
print(f"before asking:           {gini(train['target']):.4f}")
for cutoff in [0.30, 0.37]:
    g = after_the_question(train, cutoff)
    print(f"burden <= {cutoff:.2f}:          {g:.4f}")
