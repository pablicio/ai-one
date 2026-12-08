import random


def predict(pc, qd, bd):
    # the model: dot product plus the record's fame
    return sum(x * y for x, y in zip(pc, qd)) + bd


def matrix(purchases, n_records):
    # one row per customer: 1 if they bought the record, 0 if not
    r = [[0] * n_records for _ in purchases]
    for c, records in enumerate(purchases):
        for d in records:
            r[c][d] = 1
    return r


def train(r, k, eta, lam, epochs, seed, scale=0.1):
    # learns p (customers), q (records) and b (fame) by descent
    random.seed(seed)
    n_c, n_d = len(r), len(r[0])
    p = [[random.gauss(0, scale) for _ in range(k)]
         for _ in range(n_c)]
    q = [[random.gauss(0, scale) for _ in range(k)]
         for _ in range(n_d)]
    b = [0.0] * n_d
    history = []
    for _ in range(epochs):
        gp = [[2 * lam * x for x in row] for row in p]
        gq = [[2 * lam * x for x in row] for row in q]
        gb = [0.0] * n_d
        loss = 0
        for c in range(n_c):
            for d in range(n_d):
                e = predict(p[c], q[d], b[d]) - r[c][d]
                loss += e * e
                gb[d] += 2 * e
                for f in range(k):
                    gp[c][f] += 2 * e * q[d][f]
                    gq[d][f] += 2 * e * p[c][f]
        for c in range(n_c):
            for f in range(k):
                p[c][f] -= eta * gp[c][f]
        for d in range(n_d):
            for f in range(k):
                q[d][f] -= eta * gq[d][f]
            b[d] -= eta * gb[d]
        history.append(loss)
    return p, q, b, history


def recommend_factors(c, bought, p, q, b, how_many=10):
    # the score of each unbought record is the whole model
    scores = []
    for d in range(len(q)):
        if d not in bought:
            score = predict(p[c], q[d], b[d])
            scores.append((score, d))
    scores = sorted(scores, reverse=True)
    return [d for _, d in scores[:how_many]]
