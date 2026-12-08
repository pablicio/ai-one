def normalize_id(member_id):
    """The member ID with only the eleven digits, as text."""
    text = str(member_id).strip()
    for mark in ".- ":
        text = text.replace(mark, "")
    return text.zfill(11)


def credit(generation, share, rate=0.9412):
    """A member's credit in kWh and in dollars."""
    kwh = round(generation * share / 100, 2)
    return kwh, round(kwh * rate, 2)


if __name__ == "__main__":
    assert normalize_id("060.419.765-98") == "06041976598"
    assert normalize_id(6041976598) == "06041976598"
    assert credit(126809.824, 1.3954) == (1769.5, 1665.45)
    print("all checks passed")
