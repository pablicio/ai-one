import numpy as np
import pandas as pd

from ms_cida_application import ms_cida_application
from first_model import FINANCIAL, first_model
from risk.data import table, train_valid

train, _ = train_valid(table())
model = first_model(train)
scale, logistic = model[0], model[-1]
cida = ms_cida_application()

x = cida[FINANCIAL].to_numpy()[0]
z = (x - scale.mean_) / scale.scale_
piece = pd.DataFrame({"hers": x, "scaled": z,
                      "weight": logistic.coef_[0],
                      "sum": logistic.coef_[0] * z},
                     index=FINANCIAL)
print(piece.sort_values("sum", ascending=False).round(2))
total = logistic.intercept_[0] + piece["sum"].sum()
print(f"\nintercept {logistic.intercept_[0]:.2f}"
      f" + sum {piece['sum'].sum():.2f} = {total:.2f}")
print(f"probability: {1 / (1 + np.exp(-total)):.1%}")
