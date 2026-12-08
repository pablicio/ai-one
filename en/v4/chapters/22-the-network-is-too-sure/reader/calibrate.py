"""Calibration: the calibration error and the temperature."""
import torch
import torch.nn.functional as F


def by_bin(prob, labels, bins=10):
    """Mean confidence and accuracy in each confidence bin."""
    confidence, predicted = prob.max(dim=1)
    correct = (predicted == labels).float()
    edges = torch.linspace(0, 1, bins + 1)
    rows = []
    for a, b in zip(edges[:-1], edges[1:]):
        inside = (confidence > a) & (confidence <= b)
        if inside.any():
            rows.append((a.item(), b.item(),
                         int(inside.sum()),
                         confidence[inside].mean().item(),
                         correct[inside].mean().item()))
    return rows


def calibration_error(prob, labels, bins=10):
    """ECE: the mean distance between confidence and accuracy."""
    n = len(labels)
    return sum(k / n * abs(conf - accuracy)
               for _, _, k, conf, accuracy
               in by_bin(prob, labels, bins))


def temperature(logits, labels, steps=200):
    """The temperature that minimizes cross-entropy."""
    log_t = torch.zeros(1, requires_grad=True)
    optimizer = torch.optim.Adam([log_t], lr=0.05)
    for _ in range(steps):
        optimizer.zero_grad()
        loss = F.cross_entropy(logits / log_t.exp(), labels)
        loss.backward()
        optimizer.step()
    return log_t.exp().item()
