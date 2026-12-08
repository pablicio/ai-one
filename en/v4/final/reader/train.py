"""The reader's training loop: reproducible and resumable."""
import random

import numpy as np
import torch
from torch.utils.data import DataLoader


def set_seed(seed):
    """Every source of chance, at once."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)


def batches(data, size, seed=None):
    """Batches drawn with their own generator, or in order."""
    if seed is None:
        return DataLoader(data, batch_size=size)
    generator = torch.Generator().manual_seed(seed)
    return DataLoader(data, batch_size=size, shuffle=True,
                      generator=generator)


def train_epoch(model, loader, optimizer, loss_fn):
    model.train()          # dropout and normalization on
    total = 0.0
    for x, y in loader:
        loss = loss_fn(model(x), y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item() * len(y)
    return total / len(loader.dataset)


@torch.no_grad()                # no graph at evaluation
def evaluate(model, loader, loss_fn):
    model.eval()                     # stored statistics
    loss, hits = 0.0, 0
    for x, y in loader:
        z = model(x)
        loss += loss_fn(z, y).item() * len(y)
        hits += (z.argmax(dim=1) == y).sum().item()
    n = len(loader.dataset)
    return loss / n, hits / n


def save(path, model, optimizer, loader, epoch):
    """Everything needed to continue from where it stopped."""
    torch.save({"model": model.state_dict(),
                "optimizer": optimizer.state_dict(),
                "generator": loader.generator.get_state(),
                "rng": torch.get_rng_state(),  # dropout's
                "epoch": epoch}, path)


def load(path, model, optimizer, loader):
    state = torch.load(path)
    model.load_state_dict(state["model"])
    optimizer.load_state_dict(state["optimizer"])
    loader.generator.set_state(state["generator"])
    torch.set_rng_state(state["rng"])
    return state["epoch"]
