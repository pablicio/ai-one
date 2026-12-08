import pandas as pd

from trueup.timezone import pojoaque_local


def test_pojoaque_noon():
    # cause 3: noon local, written in both formats
    start = pd.Series(["2027-02-11T12:00:00",
                        "2027-02-15T15:00:00Z"])
    local = pojoaque_local(start)
    assert local.dt.hour.tolist() == [12, 12]
