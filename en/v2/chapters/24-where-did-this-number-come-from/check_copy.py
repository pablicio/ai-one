from trueup import manifest

recorded = manifest.read("data/raw_manifest.json")
copy = manifest.generate("data/wesley_copy")
for name, sha in copy.items():
    same = recorded.get(name) == sha
    print("same     " if same else "DIFFERENT", name)
