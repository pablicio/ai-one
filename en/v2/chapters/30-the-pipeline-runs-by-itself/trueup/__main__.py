"""python -m trueup --month YYYY-MM: a month's true-up."""
import argparse
import logging
import re
import sys
import tomllib
from pathlib import Path

from trueup import __version__
from trueup.pipeline import UnexpectedData, run


def valid_month(text):
    """'YYYY-MM', or the error argparse shows."""
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", text):
        raise argparse.ArgumentTypeError(
            f"{text!r} is not YYYY-MM")
    return text


def read_arguments(lst):
    p = argparse.ArgumentParser(
        prog="python -m trueup",
        description="Sunshare's credit true-up.")
    p.add_argument("--month", required=True, type=valid_month,
                   help="the true-up month, like 2027-03")
    p.add_argument("--config", default="trueup.toml",
                   help="configuration file")
    p.add_argument("--version", action="version",
                   version=f"trueup {__version__}")
    return p.parse_args(lst)


def setup_log(file):
    """Messages on the screen and, with date and time, in the file."""
    log = logging.getLogger("trueup")
    log.setLevel(logging.INFO)
    screen = logging.StreamHandler(sys.stdout)
    screen.setFormatter(logging.Formatter(
        "%(levelname)-7s %(message)s"))
    disk = logging.FileHandler(file, encoding="utf-8")
    disk.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)-7s %(message)s"))
    log.addHandler(screen)
    log.addHandler(disk)
    return log


def main(lst):
    args = read_arguments(lst)
    with open(args.config, "rb") as f:
        config = tomllib.load(f)
    folder = Path(config["output"]) / args.month
    folder.mkdir(parents=True, exist_ok=True)
    log = setup_log(folder / "trueup.log")
    log.info("trueup %s, month %s, %s", __version__, args.month,
             args.config)
    try:
        run(args.month, config)
    except UnexpectedData as error:
        log.error("stopped, nothing was saved: %s", error)
        return 1
    log.info("done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
