import pandas as pd

from originated import originated, covenant

june = pd.read_csv("data/raw/closing_collections.csv")
for name, with_model in [("with the model", True),
                         ("approving all", False)]:
    c = june.merge(originated(with_model), on="application_id")
    print(f"{name:16} on 06/30: {covenant(c):.2%}")
