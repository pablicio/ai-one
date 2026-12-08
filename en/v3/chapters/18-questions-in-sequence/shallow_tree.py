from sklearn.tree import DecisionTreeClassifier, export_text

from risk.data import table, train_valid
from risk.models import NUMERIC

train, _ = train_valid(table())
tree = DecisionTreeClassifier(max_depth=3, random_state=0)
tree.fit(train[NUMERIC], train["target"])
print(export_text(tree, feature_names=NUMERIC,
                  show_weights=True, decimals=2))
