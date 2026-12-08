"""After the extract: the applications through June and the closing."""
from datetime import date, timedelta

import numpy as np
import pandas as pd

from portfolio import loan, new_customer, risk
from collecting import outcome, status_of
from generate_portfolio import pick_customer, generate, record
from world import BUSINESSES, write, rng

START = date(2027, 3, 15)         # the Monday after the extract
END = date(2027, 6, 11)           # the last application of the series
LOOK = date(2027, 6, 14)          # Ícaro looks at collections
CLOSING = date(2027, 6, 30)       # the covenant is measured
PER_DAY = 45
FEST = date(2027, 5, 10)          # the vendors arrive
EXTRA_FEST = 18                   # extra applications per day


def vendor(n, when):
    """A new customer who sells at the festival: a recent business."""
    c = new_customer(n, when)
    c["kind"] = "festival vendor"
    median = BUSINESSES["festival vendor"][1]
    c["revenue"] = float(median * rng.lognormal(0, 0.35))
    c["business_start"] = when - timedelta(
        days=int(rng.gamma(1.5, 60)))
    return c


def one_application(customers, day, n, fest):
    if fest:
        c = vendor(len(customers) + 1, day)
        customers.append(c)
    else:
        c = pick_customer(customers, day, len(customers) + 1)
    c["lates"] = sum(1 for d in c.get("lates_on", [])
                     if d < day)
    e = loan(c, day, n)
    if fest:
        e["channel"] = str(rng.choice(["market", "street"]))
    f = outcome(e, risk(c, e, day))
    record(c, e, f)
    return e, f


def production():
    customers, old, ends = generate()   # the world of the extract
    # from here on, another draw: the extract does not change
    rng.bit_generator.state = (
        np.random.default_rng(2028).bit_generator.state)
    n = len(old)
    new, new_ends = [], []
    day = START
    while day <= END:
        if day.weekday() < 5:
            extra = EXTRA_FEST if day >= FEST else 0
            for k in range(PER_DAY + extra):
                n += 1
                fest = k >= PER_DAY
                e, f = one_application(customers, day, n, fest)
                new.append(e)
                new_ends.append(f)
        day += timedelta(days=1)
    look = [status_of(e, f, LOOK)
            for e, f in zip(new, new_ends)]
    all_ = zip(old + new, ends + new_ends)
    close = [status_of(e, f, CLOSING) for e, f in all_]
    return (pd.DataFrame(new), pd.DataFrame(look),
            pd.DataFrame(close))


if __name__ == "__main__":
    applications, look, close = production()
    columns = ["application_id", "customer_id", "origination_date",
               "product", "amount", "installments", "purpose",
               "business_type", "channel", "age",
               "business_age_months", "customer_since_months",
               "previous_loans", "previous_delinquencies",
               "declared_revenue", "reference_phone",
               "agent"]
    write(applications[columns], "production_applications.csv")
    write(look, "production_collections.csv")
    write(close, "closing_collections.csv")
    print(f"{len(applications):,} applications from {START} to {END}")
