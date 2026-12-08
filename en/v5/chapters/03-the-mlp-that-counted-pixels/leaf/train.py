"""The training loop from volume 4, for the leaves."""
import random

import numpy as np
import torch
from torch.utils.data import DataLoader


def set_seed(seed, cores=1):
    """Every source of chance, and how many cores to use."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(cores)


def batches(data, size, seed=None):
    """Shuffled batches with their own generator, or in order."""
    if seed is None:
        return DataLoader(data, batch_size=size)
    rng = torch.Generator().manual_seed(seed)
    return DataLoader(data, batch_size=size, shuffle=True,
                      generator=rng)


def train_epoch(model, loader, optimizer, loss_fn):
    """One pass over the batches; returns the mean loss."""
    model.train()
    total, n = 0.0, 0
    for x, y in loader:
        optimizer.zero_grad()
        loss = loss_fn(model(x), y)
        loss.backward()
        optimizer.step()
        total += loss.item() * len(y)
        n += len(y)
    return total / n


@torch.no_grad()
def predict(model, loader):
    """The predicted classes and the true ones, from every batch."""
    model.eval()
    predicted, true = [], []
    for x, y in loader:
        predicted.append(model(x).argmax(dim=1))
        true.append(y)
    return torch.cat(predicted), torch.cat(true)


def accuracy(model, loader):
    predicted, true = predict(model, loader)
    return (predicted == true).float().mean().item()
