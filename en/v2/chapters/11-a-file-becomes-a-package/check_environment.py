from importlib.metadata import version
from pathlib import Path

lines = Path("requirements.txt").read_text().splitlines()
for line in lines:
    name, pinned = line.split("==")
    installed = version(name)
    mark = "ok" if installed == pinned else "DIFFERENT"
    print(f"{name:12} {pinned:8} {installed:8} {mark}")
