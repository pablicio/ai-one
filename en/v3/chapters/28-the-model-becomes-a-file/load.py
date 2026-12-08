import numpy as np
import skops.io as sio

from ms_cida_application import ms_cida_application
from risk.champion import FINAL_COLUMNS, trained
from risk.data import seal, table
from risk.purpose import with_debt

path = "models/champion-1.0.0.skops"
unknown = sio.get_untrusted_types(file=path)
print("types skops does not know in advance:")
for kind in unknown:
    print("  ", kind)

# after reading the list and agreeing with it:
model = sio.load(path, trusted=unknown)
cida = ms_cida_application()[FINAL_COLUMNS]
print(f"\nMs. Cida from the file: "
      f"{model.predict_proba(cida)[0, 1]:.1%}")

unlocked, _ = seal(with_debt(table()))
X = unlocked[FINAL_COLUMNS]
same = np.array_equal(model.predict_proba(X),
                      trained().predict_proba(X))
print("same scores as the freshly trained model:", same)
