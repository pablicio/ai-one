import json


def ran_from_scratch(path):
    """Did the cells run once each, from top to bottom?"""
    with open(path, encoding="utf-8") as f:
        notebook = json.load(f)
    code = [c for c in notebook["cells"]
              if c["cell_type"] == "code"]
    counts = [c["execution_count"] for c in code]
    expected = list(range(1, len(code) + 1))
    return counts == expected, counts


ok, counts = ran_from_scratch("trueup.ipynb")
print("ran from scratch:", ok, counts)
