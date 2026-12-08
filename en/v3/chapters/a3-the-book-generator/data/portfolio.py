"""Customers and loans, in date order, with the risk."""
from datetime import timedelta

import numpy as np

from world import (AGENTS, CHANNELS, EXTRACT, START, BUSINESSES,
                   PER_YEAR, REGIONS, payment, rng, draw)
from texts import WEIGHTS, write_purpose

NAMES = ["Ana", "Maria", "Jorge", "Antônio", "Rita", "Carla",
         "Luana", "Edson", "Valdir", "Jaqueline", "Joana",
         "Raimundo", "Cleide", "Gilmar", "Iara", "Rose",
         "Josué", "Marli", "Danilo", "Tânia", "Railda",
         "Ubiratã", "Neide", "Cosme"]
SURNAMES = ["Santos", "Souza", "Silva", "Conceição", "Jesus",
            "Oliveira", "Nascimento", "Bonfim", "Barbosa",
            "Reis", "Pereira", "Lima", "Carvalho", "Brito"]
SCAM_PHONE = "(71) 98877-1203"


def loan_dates():
    """A weekday for each loan, year by year."""
    days = []
    for year, n in PER_YEAR.items():
        end = EXTRACT if year == 2027 else START.replace(
            year=year, month=12, day=31)
        start = max(START, START.replace(year=year, day=1))
        weekdays = [start + timedelta(d)
                    for d in range((end - start).days + 1)]
        weekdays = [d for d in weekdays if d.weekday() < 5]
        days += list(rng.choice(weekdays, size=n))
    return sorted(days)


def phone(region):
    if rng.random() < 0.6:
        prefix = rng.choice(REGIONS[region][3])
        return f"(71) {prefix}-{rng.integers(1000, 9999)}"
    return (f"(71) 9{rng.integers(8100, 9999)}-"
            f"{rng.integers(1000, 9999)}")


def new_customer(n, when):
    weights = [r[0] for r in REGIONS.values()]
    region = str(draw(list(REGIONS), weights, 1)[0])
    weights = [g[0] for g in BUSINESSES.values()]
    kind = str(draw(list(BUSINESSES), weights, 1)[0])
    if when.month in (5, 6) and rng.random() < 0.15:
        kind = "festival vendor"     # the late-spring festival arrives
    income = REGIONS[region][1]
    median = BUSINESSES[kind][1] * income
    age = int(rng.integers(20, 68))
    fear = rng.random() < (0.45 if age >= 45 else 0.18)
    name = rng.choice(NAMES)
    surname = rng.choice(SURNAMES)
    return {
        "customer_id": f"C{n:05d}",
        "name": f"{name} {surname}",
        "region": region, "kind": kind,
        "age0": age, "since": when,
        "business_start": when - timedelta(
            days=int(rng.gamma(2.0, 400))),
        "revenue": float(median * rng.lognormal(0, 0.35)),
        "declares": float(rng.uniform(0.40, 0.62) if fear
                          else rng.uniform(0.85, 1.10)),
        "sole_prop": bool(rng.random() < 0.35),
        "phone": phone(region),
        "agent": AGENTS[list(REGIONS).index(region) % 6],
        "loans": 0, "lates": 0,
        "free_on": when, "blocked": False,
    }


def risk(c, e, when):
    """The real probability of reaching 90 days past due."""
    z = -1.80
    z += 8.0 * (e["real_burden"] - 0.12)
    z += 1.4 * c["lates"]
    z -= 0.85 * np.log1p(e["business_age_months"] / 12)
    z -= 0.30 * min(c["loans"], 3)
    z += BUSINESSES[c["kind"]][2] + REGIONS[c["region"]][2]
    z += 1.0 * (e["category"] == "pay debt")
    z += 0.70 * (e["age"] < 25) + 0.25 * (e["age"] > 60)
    z += {"online": 0.60, "at home": -0.20}.get(e["channel"], 0)
    new = c["loans"] == 0
    z += 0.60 * (new and when.year in (2025, 2026))
    z -= 1.3 * (e["product"] == "Sole Prop Plus")
    fest = c["kind"] == "festival vendor"
    z += 0.8 * (fest and when.month in (5, 6))
    z += rng.normal(0, 0.25)
    return 1 / (1 + np.exp(-z))


def loan(c, when, n):
    business_months = (when - c["business_start"]).days // 30
    rev = c["revenue"] * rng.lognormal(0, 0.08)
    declared = round(rev * c["declares"], -1)
    if c["loans"] == 0:
        amount = rng.uniform(500, 3500)
    else:
        amount = rng.uniform(1500, 5000)
        amount *= 1 + 0.2 * c["loans"]
    amount = float(min(8000, max(300, round(amount, -1))))
    installments = int(rng.choice([6, 9, 12, 15, 18],
                                  p=[.2, .2, .3, .15, .15]))
    sole_line = when >= START.replace(year=2026)
    sole_plus = c["sole_prop"] and sole_line and rng.random() < 0.5
    category = str(draw(list(WEIGHTS), list(WEIGHTS.values()),
                        1)[0])
    purpose = write_purpose(category)
    channel = str(rng.choice(CHANNELS))
    p = payment(amount, installments)
    years = (when - c["since"]).days // 365
    customer_months = (when - c["since"]).days // 30
    return {
        "application_id": f"P{n:05d}",
        "customer_id": c["customer_id"],
        "origination_date": when,
        "product": ("Sole Prop Plus" if sole_plus
                    else "Working capital"),
        "amount": amount, "installments": installments,
        "purpose": purpose, "category": category,
        "business_type": c["kind"], "region": c["region"],
        "channel": channel,
        "age": c["age0"] + years,
        "business_age_months": int(business_months),
        "customer_since_months": customer_months,
        "previous_loans": c["loans"],
        "previous_delinquencies": c["lates"],
        "declared_revenue": float(declared),
        "real_revenue": round(rev, 2),
        "real_burden": p / rev,
        "reference_phone": c["phone"],
        "sole_prop": c["sole_prop"], "agent": c["agent"],
    }
