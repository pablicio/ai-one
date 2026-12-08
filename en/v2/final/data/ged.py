"""Each month's true-up and the utility's files."""
import numpy as np

from register import dashed
from sky import RAIN, DAY_CLOUD, PROFILE
from world import (API_V2, RAW, DAYS, FIRMWARE, RATE, european,
                   day, save, months, rng)


def generation(energy, present, d0, d1, spreadsheet=False):
    # kWh of each plant between days d0 and d1 (exclusive)
    a = energy["espanola"][d0:d1].sum()
    b = np.clip(energy["pojoaque"][d0:d1], 0, None).sum()
    c = (energy["tesuque"][d0:d1]
         * present[d0:d1, :, None]).sum()
    if spreadsheet:
        for d in range(d0, d1):
            if FIRMWARE[0] <= day(d) <= FIRMWARE[1]:
                a -= energy["espanola"][d].sum() * 0.999
            if day(d) >= API_V2:     # afternoon read in UTC
                afternoon = energy["pojoaque"][d, 16 * 12:]
                b -= np.clip(afternoon, 0, None).sum()
    return {"espanola": round(float(a), 3),
            "pojoaque": round(float(b), 3),
            "tesuque": round(float(c), 3)}


def credits(people, gen):
    # kWh and $ of each member by the share
    out = {}
    for p in people:
        kwh = round(gen[p["plant"]] * p["share"] / 100, 2)
        out[p["member_id"]] = (kwh, round(kwh * RATE, 2))
    return out


def sent_id(p):
    # the ID the spreadsheet sent: the one on the active card
    if p.get("reregistered"):
        return str(int(p["member_id"]))      # the zero is gone
    return dashed(p["member_id"])


def write_ged(people, energy, present):
    folder = RAW / "ged"
    (folder / "compensation").mkdir(parents=True, exist_ok=True)
    (RAW / "submissions").mkdir(parents=True, exist_ok=True)
    premise = {p["member_id"]: 3000000 + int(rng.integers(0, 999999))
               for p in people}
    for month, d0, d1 in months():
        if month == "2027-03":
            break                # March has not been trued up yet
        actual = generation(energy, present, d0, d1)
        used = generation(energy, present, d0, d1,
                          spreadsheet=True)
        sent = credits(people, used)
        lines = ["Member ID;Name;kWh;Amount"]
        for p in people:
            kwh, amount = sent[p["member_id"]]
            lines.append(f"{sent_id(p)};{p['name']};"
                         f"{european(kwh, 2)};{european(amount, 2)}")
        save(RAW / "submissions" / f"trueup_{month}.csv", lines,
             "utf-8")
        reregistered = month >= "2027-02"
        hq = sum(actual.values())
        lines = ["Año;Premise;Member ID;Name;kWh compensated;Amount ($)"]
        for p in people:
            kwh, amount = sent[p["member_id"]]
            if reregistered and p.get("reregistered"):
                kwh, amount = 0.0, 0.0  # ID not found
            hq -= kwh
            lines.append(f"{month};{premise[p['member_id']]};"
                         f"{dashed(p['member_id'])};{p['name']};"
                         f"{european(kwh, 2)};{european(amount, 2)}")
        hq = round(hq, 2)
        lines.append(f"{month};3000000;00.000.000/0001-00;"
                     f"SUNSHARE CO-OP HQ;{european(hq, 2)};"
                     f"{european(round(hq * RATE, 2), 2)}")
        name = f"compensation_{month}.csv"
        file = folder / "compensation" / name
        save(file, lines, "latin-1")


def write_usage(people):
    folder = RAW / "ged" / "usage"
    folder.mkdir(parents=True, exist_ok=True)
    mean = np.array([max(p["usage"], 90) / 30
                     for p in people])
    for month, d0, d1 in months():
        lines = ["date,member_id,kwh"]
        for d in range(d0, d1):
            today = day(d)
            factor = 0.9 if today.weekday() == 6 else 1.0
            heat = 1 + 0.12 * (1 - RAIN[d])
            kwh = mean * factor * heat * rng.lognormal(
                0, 0.18, len(people))
            for p, v in zip(people, kwh):
                lines.append(f"{today},{dashed(p['member_id'])},"
                             f"{v:.2f}")
        if month == "2027-02":         # an O in place of a zero
            fields = lines[18402].split(",")
            fields[1] = "O" + fields[1][1:]
            lines[18402] = ",".join(fields)
        save(folder / f"usage_{month}.csv", lines, "utf-8")


def write_station():
    lines = ["datetime,irradiance_w_m2,"
             "temperature_c,rain_mm"]
    for d in range(DAYS):
        for h in range(24):
            sun = PROFILE[d, h * 12:(h + 1) * 12].mean()
            irr = (1050 * sun * DAY_CLOUD[d]
                   * rng.uniform(0.85, 1))
            temp = (19 + 9 * sun - 2 * RAIN[d]
                    + rng.normal(0, 0.8))
            rain = 0.0
            chance = 0.12 * RAIN[d] * (1 - DAY_CLOUD[d])
            if rng.random() < chance:
                rain = rng.exponential(4)
            lines.append(f"{day(d)} {h:02d}:00,{irr:.0f},"
                         f"{temp:.1f},{rain:.1f}")
    save(RAW / "weather_espanola.csv", lines, "utf-8")
