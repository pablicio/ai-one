"""Download MNIST once and check each file."""
import hashlib
import urllib.request
from pathlib import Path

MIRROR = "https://ossci-datasets.s3.amazonaws.com/mnist/"
FOLDER = Path("data/raw/mnist")
FILES = {
    "train-images-idx3-ubyte.gz": (
        "440fcabf73cc546fa21475e81ea37026"
        "5605f56be210a4024d2ca8f203523609"),
    "train-labels-idx1-ubyte.gz": (
        "3552534a0a558bbed6aed32b30c495cc"
        "a23d567ec52cac8be1a0730e8010255c"),
    "t10k-images-idx3-ubyte.gz": (
        "8d422c7b0a1c1c79245a5bcf07fe86e3"
        "3eeafee792b84584aec276f5a2dbc4e6"),
    "t10k-labels-idx1-ubyte.gz": (
        "f7ae60f92e00ec6debd23a6088c31dbd"
        "2371eca3ffa0defaefb259924204aec6"),
}

FOLDER.mkdir(parents=True, exist_ok=True)
for name, expected in FILES.items():
    dest = FOLDER / name
    if not dest.exists():
        urllib.request.urlretrieve(MIRROR + name, dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    if digest != expected:
        dest.unlink()
        raise SystemExit(f"{name}: the file does not match")
    print(f"ok  {name}  {dest.stat().st_size:>10,} bytes")
