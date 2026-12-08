from trueup.calculation import credit
from trueup.generation import daily_generation
from trueup.reading import read_register

readings = daily_generation("2027-02")
by_plant = readings.groupby("plant")["kwh"].sum().round(3)
reg = read_register()
dirceu = reg[reg["Code"] == 2959].iloc[0]
generation = by_plant[dirceu["Plant"]]
kwh, dollars = credit(generation, dirceu["Share (%)"])
print(f"Dirceu: {kwh:,.2f} kWh, ${dollars:,.2f}")
