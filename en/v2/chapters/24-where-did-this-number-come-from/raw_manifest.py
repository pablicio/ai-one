from trueup import manifest

m = manifest.generate("data/raw")
manifest.write(m, "data/raw_manifest.json")
print(f"{len(m)} files in data/raw_manifest.json")
submission = m["submissions/trueup_2027-02.csv"]
print("submissions/trueup_2027-02.csv:", submission[:16], "...")
