"""Regression: the February 2027 error cannot come back."""
import pytest

from trueup.calculation import credit
from trueup.generation import daily_generation
from trueup.reading import read_register

FEBRUARY = {"Tesuque": 126809.824,
             "Pojoaque": 186790.392,
             "Española": 259313.777}


@pytest.fixture(scope="module")
def generation():
    readings = daily_generation("2027-02")
    return readings.groupby("plant")["kwh"].sum().round(3)


def test_generation_by_plant(generation):
    expected = pytest.approx(FEBRUARY, abs=0.01)
    assert generation.to_dict() == expected


def test_total_credit(generation):
    reg = read_register()
    active = reg[reg["Status"] == "Active"]
    pairs = zip(active["Plant"], active["Share (%)"])
    dollars = [credit(generation[u], c)[1] for u, c in pairs]
    assert round(sum(dollars), 2) == 539_226.73
