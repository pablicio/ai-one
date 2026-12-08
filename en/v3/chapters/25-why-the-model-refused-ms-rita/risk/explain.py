"""Explain a decision: what if a column were the typical one?"""
import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype


def typical(t, column):
    """The median of a number; the most common value of the rest."""
    x = t[column]
    if is_numeric_dtype(x) and not is_bool_dtype(x):
        return x.median()
    return x.mode()[0]


def what_if(model, application, base, columns):
    """How much the risk changes swapping each column for the typical."""
    risk = model.predict_proba(application[columns])[0, 1]
    rows = []
    for c in columns:
        other = application.copy()
        other[c] = typical(base, c)
        new = model.predict_proba(other[columns])[0, 1]
        rows.append({"column": c, "hers": application[c].iloc[0],
                     "typical": other[c].iloc[0],
                     "change": new - risk})
    table = pd.DataFrame(rows).set_index("column")
    return risk, table.sort_values("change")
