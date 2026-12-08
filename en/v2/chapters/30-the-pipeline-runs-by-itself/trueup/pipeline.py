"""A month's true-up, from the raw data to GED's file."""
import logging
from pathlib import Path

import pandas as pd

from trueup import manifest
from trueup.calculation import leftover
from trueup.dictionary import SOURCES
from trueup.generation import daily_generation
from trueup.reading import (RAW, read_tesuque,
                            read_register, read_espanola)
from trueup.cleaning import normalized_id

log = logging.getLogger("trueup")


class UnexpectedData(Exception):
    """The raw data is not as the pipeline expects."""


def check_raw(config):
    """Stop everything if a raw file changed or vanished."""
    before = manifest.read(config["manifest"])
    now = manifest.generate(config["raw"])
    changed = manifest.compare(before, now)
    for name in changed["changed"]:
        log.error("changed: %s", name)
    for name in changed["missing"]:
        log.error("missing: %s", name)
    for name in changed["new"]:
        log.warning("outside the manifest: %s", name)
    if changed["changed"] or changed["missing"]:
        raise UnexpectedData("raw files outside the manifest")
    log.info("raw files checked: %d files", len(now))


def check_columns(month):
    """Stop everything if a source changed columns."""
    read = {"espanola": read_espanola(month),
             "tesuque": read_tesuque(month),
             "register": read_register()}
    for source, table in read.items():
        if list(table.columns) != SOURCES[source]["columns"]:
            raise UnexpectedData(f"{source} changed columns")
    log.info("columns checked against the data dictionary")


def calculate(month, rate):
    """Each plant's generation and each member's credit."""
    readings = daily_generation(month)
    generation = readings.groupby("plant")["kwh"].sum().round(3)
    for plant, kwh in generation.items():
        log.info("generation %-17s %12.3f kWh", plant, kwh)
    reg = read_register()
    active = reg[reg["Status"] == "Active"]
    kwh = (active["Plant"].map(generation)
           * active["Share (%)"] / 100).round(2)
    submission = pd.DataFrame({
        "Member ID": normalized_id(active["Member ID"]),
        "Name": active["Name"], "Plant": active["Plant"],
        "kWh": kwh, "Amount": (kwh * rate).round(2)})
    return generation, submission


def run(month, config):
    """The month's true-up, saved in <output>/<month>/."""
    check_raw(config)
    check_columns(month)
    generation, submission = calculate(month, config["rate"])
    for plant, kwh in generation.items():
        dollars = submission.loc[submission["Plant"] == plant, "Amount"]
        log.info("leftover for HQ, %s: $ %.2f", plant,
                 leftover(kwh, dollars, config["rate"]))
    total = submission["Amount"].sum()
    log.info("%d members, $ %s", len(submission),
             f"{total:,.2f}")

    folder = Path(config["output"]) / month
    file = folder / f"ged_submission_{month}.csv"
    for_ged = submission.drop(columns="Plant")
    for_ged.to_csv(file, sep=";", decimal=",", index=False)
    inputs = [RAW / "member_register.xlsx",
                *sorted(RAW.glob(f"inverters/*/*{month}*"))]
    source = manifest.record_source(file, inputs,
                                        "python -m trueup")
    log.info("saved %s", file.as_posix())
    log.info("submission sha256: %s...", source["sha256"][:16])
