def european_number(text):
    """'1.652,9' -> 1652.9; '--' (off) is an error."""
    text = text.strip()
    if text == "--":
        raise ValueError("empty reading: inverter off")
    return float(text.replace(".", "").replace(",", "."))


assert european_number("1.652,9") == 1652.9
assert european_number(" 936,0 ") == 936.0
try:
    european_number("--")
except ValueError as error:
    print("rejected:", error)
