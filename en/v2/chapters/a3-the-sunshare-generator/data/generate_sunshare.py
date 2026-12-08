"""Generate Sunshare's raw data.

Run once, in the project folder:
    python data/generate_sunshare.py
Writes everything into data/raw/. Same seed, same bytes.
"""
import numpy as np

from register import write_register, build_register
from sky import make_energy
from ged import write_usage, write_station, write_ged
from inverters import write_a, write_b, write_c
from world import RAW, DAYS, STEPS, PLANTS
from spreadsheet import write_spreadsheet


def generate():
    RAW.mkdir(parents=True, exist_ok=True)
    energy = {u: make_energy(mw, n)
              for u, (_, mw, n) in PLANTS.items()}
    write_a(energy["espanola"])
    write_b(energy["pojoaque"])
    down = write_c(energy["tesuque"])
    present = np.ones((DAYS, STEPS))
    for d, p in down:
        present[d, p] = 0
    people, dirceu = build_register()
    for p in people:
        base = {"residential": 180, "commercial": 1400,
                "rural": 620}[p["kind"]]
        p["usage"] = int(base * p["weight"]
                         / {"residential": 1, "commercial": 4,
                            "rural": 3}[p["kind"]])
    write_register(people)
    write_ged(people, energy, present)
    write_usage(people)
    write_station()
    write_spreadsheet(people, energy, present)


if __name__ == "__main__":
    generate()
