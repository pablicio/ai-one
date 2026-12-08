from pathlib import Path

espanola = Path("data/raw/inverters/espanola")
for file in sorted(espanola.glob("*.csv")):
    text = file.read_text()
    print(file.name, text.count("\n"))
