from trueup.reading import read_register
from trueup.cleaning import normalized_id

reg = read_register()
plant = reg[(reg["Status"] == "Active")
            & (reg["Plant"] == "Tesuque")]
names = dict(zip(normalized_id(plant["Member ID"]), plant["Name"]))
ids = set(names)
who = next(iter(ids))      # "the first" of the set
print(f"Tesuque's leftover goes to {names[who]}")
