from pathlib import Path

EXCEL_LIMIT = 1_048_576          # rows in one Excel sheet
raw = Path("data/raw")
sources = {
    "Española (A)": "inverters/espanola/*.csv",
    "Pojoaque (B)": "inverters/pojoaque/*.json",
    "Tesuque (C)": "inverters/tesuque/*.csv",
    "GED usage": "ged/usage/*.csv",
    "GED compensation": "ged/compensation/*.csv",
}
for name, pattern in sources.items():
    files = sorted(raw.glob(pattern))
    rows = 0
    for file in files:
        content = file.read_bytes()
        if file.suffix == ".json":
            rows += content.count(b'"inverter"')
        else:
            rows += content.count(b"\n")
    fits = rows <= EXCEL_LIMIT
    warning = "" if fits else "  does not fit in Excel"
    print(f"{name:16} {len(files):3} files "
          f"{rows:11,} rows{warning}")
