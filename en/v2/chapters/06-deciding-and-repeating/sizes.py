shares = [0.133, 1.3954, 0.099, 0.2591, 0.0405]
count = {"large": 0, "medium": 0, "small": 0}
for share in shares:
    if share >= 1:
        count["large"] += 1
    elif share >= 0.2:
        count["medium"] += 1
    else:
        count["small"] += 1
print(count)
