"""Manifest: the SHA-256 of each file in a folder."""
import hashlib
import json
from pathlib import Path

from trueup import __version__

CHUNK = 1024 * 1024          # reads 1 MB at a time


def sha256(path):
    """The SHA-256 of a file, in hexadecimal."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(CHUNK):
            h.update(chunk)
    return h.hexdigest()


def generate(folder):
    """{relative path: SHA-256} of each file in the folder."""
    folder = Path(folder)
    return {p.relative_to(folder).as_posix(): sha256(p)
            for p in sorted(folder.rglob("*")) if p.is_file()}


def write(manifest, dest):
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)


def read(source):
    with open(source, encoding="utf-8") as f:
        return json.load(f)


def compare(before, now):
    """What changed from one manifest to another."""
    common = before.keys() & now.keys()
    return {"changed": sorted(k for k in common
                                if before[k] != now[k]),
            "missing": sorted(before.keys() - now.keys()),
            "new": sorted(now.keys() - before.keys())}


def record_source(output, inputs, program):
    """Save, next to a result, where it came from."""
    source = {"output": Path(output).as_posix(),
              "sha256": sha256(output),
              "program": program,
              "trueup_version": __version__,
              "inputs": {Path(e).as_posix(): sha256(e)
                           for e in inputs}}
    write(source, f"{output}.source.json")
    return source
