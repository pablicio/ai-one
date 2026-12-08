"""Boosting's knobs and the ranges to search."""
from scipy.stats import loguniform, randint

from risk.models import COLUMNS

COL = COLUMNS + ["debt"]
KNOBS = {"model__learning_rate": loguniform(0.005, 0.5),
         "model__max_iter": randint(20, 1_000),
         "model__max_depth": randint(1, 7),
         "model__min_samples_leaf": randint(5, 300),
         "model__l2_regularization": loguniform(1e-3, 10)}
