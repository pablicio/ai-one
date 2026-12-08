from distances import norm


def dot_product(u, v):
    total = 0
    for a, b in zip(u, v):
        total += a * b
    return total


def cosine(u, v):
    return dot_product(u, v) / (norm(u) * norm(v))
