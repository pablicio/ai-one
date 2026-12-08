"""The trained reader, ready to read."""
import torch

from reader.model import MLP

ARCHITECTURE = {"hidden": (256, 128), "normalize": True,
                "dropout": 0.2}


def reader(path="models/reader_mnist.pt"):
    model = MLP(**ARCHITECTURE)
    model.load_state_dict(torch.load(path))
    return model.eval()               # ready to evaluate


@torch.no_grad()
def probabilities(model, images):
    return torch.softmax(model(images), dim=1)
