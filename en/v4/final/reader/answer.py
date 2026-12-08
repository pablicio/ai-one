"""The whole answer: three boxes, a number or nothing."""
import torch

from reader.decide import TEMPERATURE
from reader.crop import box, like_mnist, blank


@torch.no_grad()
def read_answer(model, sheet, question, t=TEMPERATURE):
    """The text of the three boxes, the number and the confidence."""
    text, confidence = "", 1.0
    for k in range(3):
        ink = box(sheet, question, k)
        if blank(ink):
            text += " "
            continue
        x = torch.from_numpy(like_mnist(ink))[None]
        p = (model(x) / t).softmax(dim=1)[0]
        text += str(int(p.argmax()))
        confidence *= p.max().item()
    number = text.lstrip()
    if number == "":
        return text, None, confidence         # blank
    if " " in number:
        return text, "invalid", confidence    # hole in the middle
    return text, int(number), confidence
