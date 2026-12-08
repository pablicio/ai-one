"""The money of each credit decision."""
import numpy as np

MARGIN = 0.40    # fraction of the interest that becomes profit


def gain(t, margin=MARGIN):
    """How much each loan gave (or took), if approved."""
    interest = t["payment"] * t["installments"] - t["amount"]
    good = margin * interest
    loss = -t["outstanding_balance"]
    return np.where(t["target"] == 0, good, loss)


def profit(p, values, cutoff):
    """The profit of approving anyone below the cutoff."""
    return values[p < cutoff].sum()
