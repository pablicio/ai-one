"""Honest probabilities: folds, calibration, temperature."""
import torch

from leaf.dataset import split, table
from leaf.borrowed import train_head


def out_of_fold_scores(x, y):
    """Training scores, each farm judged by a head that
    did not see it (chapters 18 and 20)."""
    rows = [f for f in table()
            if split(f["farm"]) == "train"]
    farms = sorted({f["farm"] for f in rows})
    fold = torch.tensor([farms.index(f["farm"]) % 5
                         for f in rows])
    scores = torch.zeros(len(y), 6)
    for k in range(5):
        head = train_head(x[fold != k], y[fold != k])
        with torch.no_grad():
            scores[fold == k] = head(x[fold == k])
    return scores


def ece(prob, y, bands=10):
    """Expected calibration error: the mean, weighted by the
    number of photos, of |accuracy − confidence| in each band."""
    conf, predicted = prob.max(dim=1)
    correct = (predicted == y).float()
    total = 0.0
    for i in range(bands):
        low, high = i / bands, (i + 1) / bands
        inside = (conf > low) & (conf <= high)
        if inside.any():
            gap = correct[inside].mean() - conf[inside].mean()
            total += inside.float().mean() * gap.abs()
    return float(total)


def temperature(scores, y):
    """The temperature T that minimizes the cross-entropy of
    softmax(scores / T) (Guo et al., 2017)."""
    log_t = torch.zeros(1, requires_grad=True)
    optimizer = torch.optim.LBFGS([log_t], max_iter=100)

    def step():
        optimizer.zero_grad()
        loss = torch.nn.functional.cross_entropy(
            scores / log_t.exp(), y)
        loss.backward()
        return loss

    optimizer.step(step)
    return log_t.exp().item()
