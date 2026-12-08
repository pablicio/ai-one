def eu(value, places=2):
    """1234.5 -> '1.234,50'"""
    text = f"{value:,.{places}f}"
    return text.translate(str.maketrans(",.", ".,"))


assert eu(1652.9, 1) == "1.652,9"
assert eu(0.5) == "0,50"
assert eu(1234567.891) == "1.234.567,89"
print(eu(126809.824, 3))
