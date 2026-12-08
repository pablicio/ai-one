from trueup.generation import daily_generation


def test_no_day_a_thousand_times_smaller():
    readings = daily_generation("2027-02")
    by_day = readings.groupby(["plant", "date"])["kwh"].sum()
    mean = by_day.groupby("plant").transform("mean")
    assert (by_day >= 0.2 * mean).all()
