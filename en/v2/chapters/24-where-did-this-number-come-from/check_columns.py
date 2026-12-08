from trueup.dictionary import SOURCES
from trueup.reading import (read_tesuque, read_register,
                            read_pojoaque, read_espanola)

read = {"espanola": read_espanola("2027-03"),
         "pojoaque": read_pojoaque(["2027-03-31"]),
         "tesuque": read_tesuque("2027-03"),
         "register": read_register()}
for source, table in read.items():
    expected = SOURCES[source]["columns"]
    if list(table.columns) == expected:
        print(f"{source:11} columns as in the dictionary")
    else:
        print(f"{source:11} CHANGED: {list(table.columns)}")
