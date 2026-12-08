"""python -m trueup: the true-up of one plant."""
import sys

from trueup import __version__
from trueup.register import read_members

REGISTER = "data/raw/member_register.xlsx"
HELP = """trueup {version}, Sunshare Co-op

usage: python -m trueup --plant NAME --generation KWH
     python -m trueup --help

  --plant NAME         the plant, as in the register
  --generation KWH     the plant's generation for the month, in kWh"""


def value_of(arguments, option):
    """What comes after an option on the command line."""
    return arguments[arguments.index(option) + 1]


def main(arguments):
    if not arguments or "--help" in arguments:
        print(HELP.format(version=__version__))
        return 0
    plant = value_of(arguments, "--plant")
    generation = float(value_of(arguments, "--generation"))
    of_plant = [c for c in read_members(REGISTER)
                if c.plant == plant and c.status == "Active"]
    total = sum(c.credit(generation)[0] for c in of_plant)
    print(f"{plant}: {len(of_plant)} active members")
    print(f"credits: {total:.2f} kWh of {generation:.3f}")
    print(f"leftover: {generation - total:.3f} kWh")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
