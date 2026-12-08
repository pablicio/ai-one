def normalize(vectors):
    n = len(vectors[0])
    mins = []
    maxs = []
    for i in range(n):
        column = []
        for v in vectors:
            column.append(v[i])
        mins.append(min(column))
        maxs.append(max(column))
    normalized = []
    for v in vectors:
        new = []
        for i in range(n):
            amplitude = maxs[i] - mins[i]
            new.append((v[i] - mins[i]) / amplitude)
        normalized.append(new)
    return normalized, mins, maxs
