"""Palm Credit's world: dates, regions, businesses and the draw."""
from datetime import date, timedelta
from pathlib import Path

import numpy as np

RAW = Path("data/raw")
START = date(2022, 1, 3)        # the first of the series
EXTRACT = date(2027, 3, 12)     # the extract Ícaro receives
END = date(2027, 6, 30)         # the covenant review
RATE = 0.045                    # interest per month
rng = np.random.default_rng(2027)

# loans originated per year (2027: through the extract)
PER_YEAR = {2022: 2400, 2023: 3000, 2024: 3600, 2025: 7200,
            2026: 9600, 2027: 2400}

# region: weight, relative income, risk, landline prefixes
REGIONS = {
    "Warehouse District": (0.12, 1.15, -0.20, ["3321", "3322", "3326"]),
    "Treme": (0.13, 0.90, 0.05, ["3241", "3242"]),
    "West Bank": (0.16, 0.80, 0.25,
                  ["3398", "3399", "3397"]),
    "Gentilly": (0.14, 0.85, 0.10, ["3394", "3393"]),
    "Bywater": (0.12, 0.95, 0.00, ["3375", "3374"]),
    "Uptown": (0.10, 1.30, -0.25,
               ["3358", "3359"]),
    "Mid-City": (0.11, 0.95, 0.00, ["3387", "3386"]),
    "Metairie": (0.12, 1.05, -0.05, ["3379", "3378"]),
}

# business: weight, median revenue ($/month), risk
BUSINESSES = {
    "sewing": (0.11, 3200, -0.25),
    "barbershop and salon": (0.13, 4200, -0.10),
    "food truck and snacks": (0.11, 6500, 0.10),
    "beach vendor": (0.09, 2800, 0.20),
    "phone repair": (0.08, 5200, -0.05),
    "grocery": (0.12, 7800, -0.15),
    "crafts": (0.08, 2200, 0.05),
    "festival vendor": (0.04, 3000, 0.45),
    "auto shop": (0.09, 6800, -0.05),
    "nails and beauty": (0.09, 2600, 0.00),
    "clothes and accessories": (0.06, 5400, 0.10),
}

CHANNELS = ["street", "market", "shop", "online", "at home"]
AGENTS = ["Dandara", "Rosilene", "Marcelo", "Joelma",
          "Tiago", "Cristiane"]
PRODUCTS = ["Working capital", "Sole Prop Plus"]


def day(n):
    return START + timedelta(days=int(n))


def draw(options, weights, n):
    p = np.array(weights, dtype=float)
    return rng.choice(options, size=n, p=p / p.sum())


def payment(amount, n):
    """The fixed installment (Price table) of a loan."""
    return amount * RATE / (1 - (1 + RATE) ** -n)


def write(table, name):
    RAW.mkdir(parents=True, exist_ok=True)
    table.to_csv(RAW / name, index=False,
                 lineterminator="\n")
