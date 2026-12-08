from pathlib import Path

raw = Path("data/raw")
sources = {
    "Española (A)": "inverters/espanola/*.csv",
    "Pojoaque (B)": "inverters/pojoaque/*.json",
    "Tesuque (C)": "inverters/tesuque/*.csv",
}
for name, pattern in sources.items():
    size = 0
    for file in raw.glob(pattern):
        size += file.stat().st_size
    print(f"{name:16} {size / 1_048_576:7.1f} MB")
