import json

with open("trueup.ipynb", encoding="utf-8") as f:
    notebook = json.load(f)

for n, cell in enumerate(notebook["cells"], start=1):
    source = "".join(cell["source"])
    first = source.splitlines()[0][:40]
    count = cell["execution_count"]
    print(f"cell {n}  [{count:>2}]  {first}")
    for output in cell["outputs"]:
        print("          output:", output["text"].strip())
