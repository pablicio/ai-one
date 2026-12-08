import hashlib
from pathlib import Path

raw = Path("data/raw")
for file in sorted(raw.glob("*.csv")):
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    print(digest[:16], file.name)
