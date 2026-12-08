from pathlib import Path


def which_encoding(path):
    """A guess: UTF-8 (with or without BOM) or Latin-1."""
    data = Path(path).read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        return "utf-8-sig"
    try:
        data.decode("utf-8")
        return "utf-8"
    except UnicodeDecodeError:
        return "latin-1"


b = Path("data/raw")
names = ["inverters/espanola/espanola_2027-02.csv",
         "inverters/tesuque/tesuque_2027-02.csv",
         "ged/compensation/compensation_2027-02.csv",
         "ged/usage/usage_2027-02.csv",
         "submissions/trueup_2027-02.csv"]
for name in names:
    path = b / name
    print(f"{which_encoding(path):10} {path.name}")
