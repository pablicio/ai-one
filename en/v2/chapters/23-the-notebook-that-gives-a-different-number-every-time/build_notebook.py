import json

C1 = """\
import random
import pandas as pd"""

C2 = """\
reg = pd.read_excel("data/raw/member_register.xlsx",
                    dtype={"Member ID": "string"})
active = reg[reg["Status"] == "Active"]"""

C3 = """\
# February/2027, kWh, from GED's report
GENERATION = {"Española": 259313.777,
           "Pojoaque": 186790.392,
           "Tesuque": 126809.824}
RATE = 0.9412
LOSS = 0.0045  # line loss"""

C4 = """\
for plant in GENERATION:
    GENERATION[plant] = GENERATION[plant] * (1 - LOSS)"""

C5 = """\
generation = active["Plant"].map(GENERATION)
kwh = (generation * active["Share (%)"] / 100).round(2)
credit = (kwh * RATE).round(2)"""

C6 = """\
# the rounding leftover, cent by cent, to
# members drawn from the plant
for plant, g in GENERATION.items():
    of_plant = active.index[active["Plant"] == plant]
    leftover = g * RATE - credit[of_plant].sum()
    cents = round(leftover * 100)
    step = 0.01 if cents > 0 else -0.01
    for i in random.sample(list(of_plant), abs(cents)):
        credit[i] = round(credit[i] + step, 2)"""

C7 = """\
dirceu = active["Code"] == 2959  # Mr. Dirceu
print(f"Dirceu: ${credit[dirceu].iloc[0]:,.2f}")"""

# as Matheus left it: each cell's execution number
# and the last output of cell 7
COUNTS = [1, 2, 3, 8, 9, 10, 11]
OUTPUT = "Dirceu: $1,643.07\n"

cells = []
for n, (source, count) in enumerate(
        zip([C1, C2, C3, C4, C5, C6, C7], COUNTS), start=1):
    outputs = []
    if n == 7:
        outputs = [{"output_type": "stream", "name": "stdout",
                   "text": OUTPUT}]
    cells.append({"cell_type": "code", "id": f"c{n}",
                    "execution_count": count, "metadata": {},
                    "source": source, "outputs": outputs})

notebook = {"cells": cells, "nbformat": 4,
            "nbformat_minor": 5,
            "metadata": {"language_info": {"name": "python"}}}
with open("trueup.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook, f, ensure_ascii=False, indent=1)
print(len(cells), "cells saved in trueup.ipynb")
