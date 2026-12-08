import hashlib
from pathlib import Path

FOLDER = Path("data/raw")
for name in ["photos", "masks", "lesions"]:
    digest = hashlib.sha256()
    files = sorted((FOLDER / name).iterdir())
    for file in files:
        digest.update(file.read_bytes())
    print(digest.hexdigest()[:16], name, len(files),
          "files")
for name in ["photos.csv", "boxes.csv", "review.csv"]:
    digest = hashlib.sha256((FOLDER / name).read_bytes())
    print(digest.hexdigest()[:16], name)
