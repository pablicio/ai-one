from pathlib import Path

from trueup import manifest

note = Path("data/wesley_copy/notes.txt")
note.write_text("Mr. Geraldo: call after 6 p.m.\n",
                encoding="utf-8")

recorded = manifest.read("data/raw_manifest.json")
copy = manifest.generate("data/wesley_copy")
for name, sha in copy.items():
    if name not in recorded:
        print("NOT IN THE MANIFEST", name)
    elif recorded[name] == sha:
        print("same                ", name)
    else:
        print("DIFFERENT           ", name)
