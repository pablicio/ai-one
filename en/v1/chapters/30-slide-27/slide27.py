import random

from sigmoid import sigmoid


def train_groove(r, k, eta, lam, epochs, seed, version):
    # "written": unbought pairs, target 1 (the slide)
    # "index": bought pairs, target 1 (index swapped)
    # "complete": all pairs, target r (cross-entropy)
    random.seed(seed)
    n_c, n_d = len(r), len(r[0])
    p = [[random.gauss(0, 0.1) for _ in range(k)]
         for _ in range(n_c)]
    q = [[random.gauss(0, 0.1) for _ in range(k)]
         for _ in range(n_d)]
    for _ in range(epochs):
        gp = [[2 * lam * x for x in row] for row in p]
        gq = [[2 * lam * x for x in row] for row in q]
        for c in range(n_c):
            for d in range(n_d):
                if version == "written" and r[c][d] == 1:
                    continue
                if version == "index" and r[c][d] == 0:
                    continue
                target = r[c][d] if version == "complete" else 1
                z = sum(x * y for x, y in zip(p[c], q[d]))
                e = sigmoid(z) - target
                for f in range(k):
                    gp[c][f] += e * q[d][f]
                    gq[d][f] += e * p[c][f]
        for c in range(n_c):
            for f in range(k):
                p[c][f] -= eta * gp[c][f]
        for d in range(n_d):
            for f in range(k):
                q[d][f] -= eta * gq[d][f]
    return p, q
