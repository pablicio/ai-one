import pandas as pd

from trueup import record
from trueup.calculation import RATE
from trueup.reading import RAW, read_register
from trueup.cleaning import normalized_id

GENERATION = "data/processed/daily_generation.csv"
USAGE = RAW / "ged/usage"
MONTHS = [str(m) for m in pd.period_range("2026-03", "2027-02",
                                         freq="M")]
INPUTS = [GENERATION, RAW / "member_register.xlsx"] + [
    USAGE / f"usage_{month}.csv" for month in MONTHS]


def build_table():
    """One row per member and month, with generation and usage."""
    g = pd.read_csv(GENERATION)
    generation = g.groupby([g["date"].str[:7], "plant"])["kwh"]
    generation = generation.sum().round(3)
    reg = read_register()
    active = reg[reg["Status"] == "Active"]
    base = pd.DataFrame({"id": normalized_id(active["Member ID"]),
                         "plant": active["Plant"],
                         "type": active["Type"],
                         "share": active["Share (%)"]})
    parts = []
    for month in MONTHS:
        c = pd.read_csv(USAGE / f"usage_{month}.csv",
                        dtype={"member_id": "string"})
        member_id = normalized_id(c["member_id"])
        usage = c.groupby(member_id)["kwh"].sum()
        t = base.assign(month=month)
        t["usage"] = t["id"].map(usage).fillna(0)
        of_plant = generation[month].reindex(t["plant"])
        t["generation"] = of_plant.to_numpy()
        parts.append(t)
    return pd.concat(parts, ignore_index=True)


def credit_kwh(t, p):
    """Fraction p of generation by usage; the rest, by share."""
    by_share = t["generation"] * t["share"] / 100
    plant_usage = t.groupby(["month", "plant"])["usage"]
    by_usage = (t["generation"] * t["usage"]
                   / plant_usage.transform("sum"))
    return ((1 - p) * by_share + p * by_usage).round(2)


def metrics(t, p):
    """The three metrics agreed before the results."""
    kwh = credit_kwh(t, p)
    year = pd.DataFrame({
        "id": t["id"], "kwh": kwh, "usage": t["usage"],
        "dollars": (kwh * RATE).round(2),
        "current": (credit_kwh(t, 0) * RATE).round(2),
    }).groupby("id").sum()
    idle = (year["kwh"] - year["usage"]).clip(lower=0).sum()
    moves = (year["dollars"] - year["current"]).abs().sum() / 2
    lose = (year["dollars"] < 0.9 * year["current"]).sum()
    return {"idle_credit": round(float(idle * RATE), 2),
            "changes_hands": round(float(moves), 2),
            "lose_more_than_10pct": int(lose)}


if __name__ == "__main__":
    table = build_table()
    n = table["id"].nunique()
    print(f"{len(table):,} rows: {n:,} members"
          f" x {len(MONTHS)} months")
    for name, p in [("by share", 0.0), ("by usage", 1.0)]:
        m = metrics(table, p)
        record.record("true-up rule", {"p_usage": p},
                           m, INPUTS)
        print(f"{name}:")
        for metric, value in m.items():
            print(f"  {metric:22} {value:>14,}")
