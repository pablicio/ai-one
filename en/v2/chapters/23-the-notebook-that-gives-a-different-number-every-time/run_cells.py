"""Run the cells of trueup.ipynb in a given order."""
import json
import random
import sys


def cells(path):
    with open(path, encoding="utf-8") as f:
        notebook = json.load(f)
    return ["".join(c["source"]) for c in notebook["cells"]]


def run(order, seed=0):
    random.seed(seed)         # so the book can show a number
    sources = cells("trueup.ipynb")
    kernel = {}               # the "kernel" variables
    for n in order:
        exec(sources[n - 1], kernel)
    return kernel


if __name__ == "__main__":
    run([int(n) for n in sys.argv[1:]])
