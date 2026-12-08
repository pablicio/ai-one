"""Normalization and checking of member IDs."""


class InvalidMemberId(ValueError):
    """A member ID that does not pass the check."""


def normalize_id(member_id):
    """The member ID with only the eleven digits, as text."""
    text = str(member_id).strip()
    for mark in ".- ":
        text = text.replace(mark, "")
    return text.zfill(11)


def check_digits(nine):
    """The two final digits, from the first nine."""
    d = [int(c) for c in nine]
    for n in (9, 10):
        total = sum(v * (n + 1 - i) for i, v in enumerate(d))
        d.append(total * 10 % 11 % 10)
    return d[9:]


def check_id(member_id):
    """The normalized member ID, or InvalidMemberId with the reason."""
    text = normalize_id(member_id)
    if not text.isdigit():
        raise InvalidMemberId(f"has a letter or mark: {member_id!r}")
    if len(text) != 11:
        raise InvalidMemberId(f"does not have 11 digits: {member_id!r}")
    end = [int(c) for c in text[9:]]
    if check_digits(text[:9]) != end:
        raise InvalidMemberId(f"wrong check digit: {member_id!r}")
    return text
