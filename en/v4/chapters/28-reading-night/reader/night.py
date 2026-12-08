"""Read a whole card at once."""
import numpy as np
import torch

from reader.decide import TEMPERATURE
from reader.crop import box, like_mnist, blank


def crop_boxes(sheet):
    """The written boxes, in a batch, and where each one was."""
    images, where = [], []
    for q in range(10):
        for k in range(3):
            ink = box(sheet, q, k)
            if not blank(ink):
                images.append(like_mnist(ink))
                where.append((q, k))
    return torch.from_numpy(np.stack(images)), where


@torch.inference_mode()
def read_card(model, sheet):
    """The ten answers: text, number and confidence."""
    images, where = crop_boxes(sheet)
    p = (model(images) / TEMPERATURE).softmax(dim=1)
    confidence, digit = p.max(dim=1)
    texts = [[" "] * 3 for _ in range(10)]
    conf = [1.0] * 10
    for (q, k), d, c in zip(where, digit.tolist(),
                            confidence.tolist()):
        texts[q][k] = str(d)
        conf[q] *= c
    out = []
    for q in range(10):
        text = "".join(texts[q])
        number = text.lstrip()
        read = (None if number == "" else "invalid"
                if " " in number else int(number))
        out.append((text, read, conf[q]))
    return out
