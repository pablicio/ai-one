"""Watch the model in production: the input changes first."""
import numpy as np

FLOOR = 1e-4           # avoids log of zero in an empty bin


def psi(reference, new, bins=10):
    """The stability index between two samples."""
    steps = np.linspace(0, 1, bins + 1)
    cuts = np.quantile(reference, steps)
    cuts = np.unique(cuts)
    cuts[0], cuts[-1] = -np.inf, np.inf
    a = np.histogram(reference, cuts)[0] / len(reference)
    b = np.histogram(new, cuts)[0] / len(new)
    a, b = np.maximum(a, FLOOR), np.maximum(b, FLOOR)
    return float(((b - a) * np.log(b / a)).sum())


def psi_categories(reference, new):
    """The same index, with one bin per category."""
    a = reference.value_counts(normalize=True)
    b = new.value_counts(normalize=True)
    a, b = a.align(b, fill_value=0)
    a, b = np.maximum(a, FLOOR), np.maximum(b, FLOOR)
    return float(((b - a) * np.log(b / a)).sum())


def status(value):
    if value >= 0.25:
        return "alert"
    return "watch" if value >= 0.10 else "stable"
