import pandas as pd

name = "member_register.xlsx"
original = pd.read_excel(f"data/raw/{name}",
                         dtype={"Member ID": "string"})
from_copy = pd.read_excel(f"data/wesley_copy/{name}",
                         dtype={"Member ID": "string"})
print("same data:", original.equals(from_copy))
