def normalize_id(member_id):
    text = str(member_id).strip()
    for mark in ".- ":
        text = text.replace(mark, "")
    return text


assert normalize_id("060.419.765-98") == "06041976598"
assert normalize_id(6041976598) == "06041976598"
print("all checks passed")
