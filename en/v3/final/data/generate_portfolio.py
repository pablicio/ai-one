"""Generates Palm Credit's synthetic book in data/raw.

    python data/generate_portfolio.py
"""
from datetime import date, timedelta

import pandas as pd

from portfolio import (SCAM_PHONE, loan_dates,
                       loan, new_customer, risk)
from collecting import outcome, status_of
from world import EXTRACT, write, rng

REPEAT = {2022: 0.25, 2023: 0.40, 2024: 0.50, 2025: 0.30,
          2026: 0.45, 2027: 0.50}
CIDA = [date(2022, 2, 14), date(2023, 1, 16),
        date(2023, 11, 20), date(2024, 10, 7),
        date(2025, 8, 11), date(2026, 7, 6), date(2027, 3, 8)]
SCAM = [date(2027, 2, 8) + timedelta(days=d % 5)
        for d in range(9)]


def ms_cida():
    c = new_customer(0, date(2021, 3, 1))
    c.update({"customer_id": "C00000",
              "name": "Aparecida Santos", "region": "Bywater",
              "kind": "sewing", "age0": 53,
              "business_start": date(2019, 5, 1),
              "revenue": 4200.0, "declares": 0.43,
              "sole_prop": False, "phone": "(71) 3375-2210",
              "agent": "Dandara"})
    return c


def scammer(n):
    c = new_customer(n, SCAM[0])
    c.update({"kind": "clothes and accessories",
              "region": "Warehouse District", "phone": SCAM_PHONE,
              "agent": "Tiago", "revenue": 9500.0,
              "declares": 1.0,
              "age0": int(rng.integers(23, 32)),
              "business_start": SCAM[0] - timedelta(900)})
    return c


def pick_customer(customers, when, n):
    """An old customer who can renew, or a new one."""
    if customers and rng.random() < REPEAT[when.year]:
        for _ in range(25):
            c = customers[int(rng.integers(len(customers)))]
            if (not c["blocked"] and c["free_on"] <= when
                    and c["customer_id"] != "C00000"):
                return c
    c = new_customer(n, when)
    customers.append(c)
    return c


def record(c, e, f):
    """Updates the customer's history after origination."""
    c["loans"] += 1
    mid = (e["installments"] + 1) // 2
    c["free_on"] = e["origination_date"] + timedelta(30 * mid)
    if f["stops_on"] is not None:
        c["blocked"] = True
    if f["late_days"] >= 30:
        c.setdefault("lates_on", []).append(f["late_on"])


def generate():
    customers, loans, outcomes = [ms_cida()], [], []
    calendar = [(d, "ordinary") for d in loan_dates()]
    calendar += [(d, "cida") for d in CIDA]
    calendar += [(d, "scam") for d in SCAM]
    calendar.sort(key=lambda x: (x[0], x[1]))
    for n, (when, who) in enumerate(calendar, start=1):
        if who == "cida":
            c = customers[0]
        elif who == "scam":
            c = scammer(len(customers) + 1)
            customers.append(c)
        else:
            new = len(customers) + 1
            c = pick_customer(customers, when, new)
        c["lates"] = sum(1 for d in c.get("lates_on", [])
                         if d < when)
        e = loan(c, when, n)
        if who == "cida" and when == CIDA[-1]:
            e.update({"amount": 6000.0, "installments": 12})
        if who == "scam":
            e.update({"amount": 8000.0, "installments": 18,
                      "channel": "online",
                      "category": "inventory",
                      "purpose": "buy merchandise",
                      "declared_revenue": 9500.0})
        p = risk(c, e, when)
        p = {"cida": 0.0, "scam": 1.0}.get(who, p)
        f = outcome(e, p)
        if who == "scam":
            f["stops_on"] = when + timedelta(days=30)
        e["real_risk"] = p
        record(c, e, f)
        loans.append(e)
        outcomes.append(f)
    return customers, loans, outcomes


def export(customers, loans, outcomes, today):
    tab = pd.DataFrame(loans)
    file = pd.DataFrame(customers).rename(
        columns={"kind": "business_type",
                 "phone": "reference_phone"})
    write(file[["customer_id", "name", "region", "business_type",
                "reference_phone", "sole_prop"]], "customers.csv")
    columns = ["application_id", "customer_id", "origination_date",
               "product", "amount", "installments", "purpose",
               "business_type", "channel", "age",
               "business_age_months", "customer_since_months",
               "previous_loans", "previous_delinquencies",
               "declared_revenue", "reference_phone",
               "agent"]
    write(tab[columns], "loans.csv")
    situ = [status_of(e, f, today)
            for e, f in zip(loans, outcomes)]
    write(pd.DataFrame(situ), "collections.csv")
    visited = tab[tab["customer_id"] != "C00000"].sample(
        n=2400, random_state=2027)
    rev = visited["real_revenue"].to_numpy()
    error = rng.normal(1, 0.06, len(rev))
    write(pd.DataFrame({
        "application_id": visited["application_id"].to_numpy(),
        "visit_date": visited["origination_date"].to_numpy(),
        "verified_revenue": (rev * error).round(-1)}),
        "visits.csv")
    labeled = tab.sample(n=1500, random_state=7)
    write(labeled[["application_id", "category"]].rename(
        columns={"category": "purpose_category"}),
        "labeled_purposes.csv")
    return tab


if __name__ == "__main__":
    customers, loans, outcomes = generate()
    tab = export(customers, loans, outcomes, EXTRACT)
    print(f"{len(tab):,} loans, "
          f"{tab['customer_id'].nunique():,} customers")
