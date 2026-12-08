"""Experiment log: one row per run."""
import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path

from trueup import __version__
from trueup.manifest import sha256

LOG = Path("experiments/log.csv")
FIELDS = ["when", "experiment", "trueup_version", "inputs",
          "parameters", "metrics"]


def input_hash(files):
    """A single SHA-256, made from each file's SHA-256."""
    paths = sorted(Path(a).as_posix() for a in files)
    text = "\n".join(f"{sha256(c)}  {c}" for c in paths)
    return hashlib.sha256(text.encode()).hexdigest()


def record(experiment, parameters, metrics, files):
    """Append a run at the end of the log."""
    LOG.parent.mkdir(exist_ok=True)
    new = not LOG.exists()
    now = datetime.now().isoformat(timespec="seconds")
    row = {"when": now,
             "experiment": experiment,
             "trueup_version": __version__,
             "inputs": input_hash(files),
             "parameters": json.dumps(parameters),
             "metrics": json.dumps(metrics)}
    with LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
