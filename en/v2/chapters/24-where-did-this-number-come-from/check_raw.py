from trueup import manifest

before = manifest.read("data/raw_manifest.json")
now = manifest.generate("data/raw")
changed = manifest.compare(before, now)
for kind, files in changed.items():
    print(f"{kind}: {len(files)}", *files)
if any(changed.values()):
    raise SystemExit("the raw data changed")
print("raw data checked against the manifest")
