import pandas as pd

from trueup.cleaning import espanola_in_kwh, normalized_id


def test_member_id_with_and_without_dash():
    # cause 1: the member ID that lost the zero
    ids = pd.Series(["060.419.765-98", "6041976598"])
    right = ["06041976598", "06041976598"]
    assert normalized_id(ids).tolist() == right


def test_espanola_in_kwh():
    # cause 2: a day in Wh (2/8) and a day in kWh (2/10)
    a = pd.DataFrame({"Date": ["08/02/2027", "08/02/2027",
                               "10/02/2027", "10/02/2027"],
                      "Energy": [1234.5, 0.0, 1.2345, 0.0]})
    assert espanola_in_kwh(a).tolist() == [1.2345, 0, 1.2345, 0]
