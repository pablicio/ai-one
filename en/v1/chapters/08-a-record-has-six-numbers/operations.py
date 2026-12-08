def add(u, v):
    result = []
    for a, b in zip(u, v):
        result.append(a + b)
    return result


def scale(k, v):
    result = []
    for a in v:
        result.append(k * a)
    return result


def mean(vectors):
    total = vectors[0]
    for v in vectors[1:]:
        total = add(total, v)
    return scale(1 / len(vectors), total)
