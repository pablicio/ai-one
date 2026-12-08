text = "228.566,168"
kwh = float(text.replace(".", "").replace(",", "."))
dollars = round(kwh * 0.9412, 2)
swap = str.maketrans(",.", ".,")
print(f"{kwh} kWh")
print("$ " + f"{dollars:,.2f}".translate(swap))
