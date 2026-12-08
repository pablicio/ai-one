"""The model chosen in chapter 21, ready to use."""
from risk.data import seal, table
from risk.purpose import with_debt
from risk.models import COLUMNS, boosting

FINAL_COLUMNS = COLUMNS + ["debt"]
KNOBS = {"learning_rate": 0.112, "max_iter": 325,
         "max_depth": 1, "min_samples_leaf": 74,
         "l2_regularization": 0.0225}


def champion():
    """The boosting with the search knobs, still untrained."""
    knobs = {f"model__{k}": v for k, v in KNOBS.items()}
    return boosting().set_params(**knobs)


def trained():
    """Trains the champion on everything that is not sealed."""
    unlocked, _ = seal(with_debt(table()))
    model = champion()
    model.fit(unlocked[FINAL_COLUMNS], unlocked["target"])
    return model
