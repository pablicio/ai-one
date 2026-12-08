from trueup import manifest

path = "data/processed/trueup_2027-02_corrected.csv"
source = manifest.read(path + ".source.json")

problems = []
if manifest.sha256(source["output"]) != source["sha256"]:
    problems.append(source["output"])
for input_, sha in source["inputs"].items():
    if manifest.sha256(input_) != sha:
        problems.append(input_)

n = len(source["inputs"])
if problems:
    print("changed:", *problems)
else:
    print(f"result and {n} inputs checked")
