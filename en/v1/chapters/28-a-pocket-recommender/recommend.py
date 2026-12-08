from similarity import cosine


def columns(purchases, n_records):
    # the vector of each record: 1 for each customer who bought it
    vectors = [[0] * len(purchases) for _ in range(n_records)]
    for c, records in enumerate(purchases):
        for d in records:
            vectors[d][c] = 1
    return vectors


def similarities(purchases, n_records):
    # the cosine matrix between all pairs of records
    vectors = columns(purchases, n_records)
    return [[cosine(u, v) for v in vectors] for u in vectors]


def recommend(bought, sim, how_many=10):
    # score of each unbought record: sum of the similarities
    # with the records the customer already has
    scores = []
    for d in range(len(sim)):
        if d not in bought:
            score = sum(sim[d][c] for c in bought)
            scores.append((score, d))
    scores = sorted(scores, reverse=True)
    return [d for _, d in scores[:how_many]]
