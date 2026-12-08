"""The log of each reading, to remake it later."""
import hashlib
import json

import torch

from reader.decide import TEMPERATURE
from reader.crop import box, like_mnist, blank


def digest(data):
    """The first 16 digits of the SHA-256."""
    return hashlib.sha256(data).hexdigest()[:16]


def version(model):
    """The fingerprint of the weights, not of the file."""
    weights = b"".join(v.numpy().tobytes()
                       for v in model.state_dict().values())
    return digest(weights)


@torch.no_grad()
def read_boxes(model, sheet, question):
    """The inputs and the logits of each written box."""
    torch.set_num_threads(1)        # the arithmetic, always the same
    boxes = []
    for k in range(3):
        ink = box(sheet, question, k)
        if blank(ink):
            boxes.append(None)
            continue
        x = like_mnist(ink)
        z = model(torch.from_numpy(x)[None])[0]
        boxes.append({"input": digest(x.tobytes()),
                      "logits": z.tolist()})
    return boxes


def record(file, application, question, sheet, model, lim):
    """Read an answer and write everything that decided it."""
    boxes = read_boxes(model, sheet, question)
    text, confidence = "", 1.0
    for c in boxes:
        if c is None:
            text += " "
            continue
        z = torch.tensor(c["logits"])
        p = (z / TEMPERATURE).softmax(0)
        text += str(int(p.argmax()))
        confidence *= p.max().item()
    number = text.lstrip()
    valid = " " not in number
    r = {"application": int(application), "question": question + 1,
         "card": digest(sheet.tobytes()),
         "model": version(model), "temperature": TEMPERATURE,
         "threshold": lim, "boxes": boxes, "text": text,
         "read": int(number) if number and valid else None,
         "confidence": confidence,
         "destination": "reader" if valid and confidence >= lim
         else "review"}
    file.write(json.dumps(r, ensure_ascii=False) + "\n")
    return r


def reread(entry, sheet, model):
    """Redo the reading and say whether it came out exactly the same."""
    if version(model) != entry["model"]:
        return "refused: another reader"
    if digest(sheet.tobytes()) != entry["card"]:
        return "refused: another card"
    q = entry["question"] - 1
    if read_boxes(model, sheet, q) == entry["boxes"]:
        return "identical, bit for bit"
    return "DIFFERENT"
