"""Corrections of the raw sources."""


def normalized_id(series):
    """A member-ID column with only the eleven digits."""
    digits = series.str.replace(r"\D", "", regex=True)
    return digits.str.zfill(11)


def espanola_in_kwh(a):
    """Manufacturer A's Energy column, always in kWh.

    The firmware exports in Wh; from 2/9 to 2/11/2027, it exported
    in kWh (display photo and the manufacturer's email in
    evidence/). A day whose maximum is below 10 can only be in kWh:
    in Wh, the maximum of a generating day is in the hundreds.
    """
    maximum = a.groupby("Date")["Energy"].transform("max")
    return a["Energy"].where(maximum < 10, a["Energy"] / 1000)
