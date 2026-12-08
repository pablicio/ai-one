from pathlib import Path

import skops.io as sio

from risk.champion import trained

VERSION = "1.0.0"
dest = Path("models") / f"champion-{VERSION}.skops"
dest.parent.mkdir(exist_ok=True)
sio.dump(trained(), dest)
print(f"written: {dest}")
