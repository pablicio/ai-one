import time
import warnings

import torch
from torch import nn

from data.summer import CARDS, summer_card
from reader.load import reader
from reader.night import crop_boxes

torch.set_num_threads(1)
house = reader("models/reader_house.pt")
with warnings.catch_warnings():
    warnings.simplefilter("ignore")     # deprecated: see the text
    int8 = torch.ao.quantization.quantize_dynamic(
        house, {nn.Linear}, dtype=torch.qint8)
total = {"cards": CARDS}


def timeit(name, function, n, unit, times=1):
    """The best of a few measures, projected for the night."""
    best = float("inf")
    for _ in range(times):
        start = time.perf_counter()
        result = function()
        best = min(best, time.perf_counter() - start)
    night = best / n * total[unit]
    print(f"{name:30} {n / best:9,.0f} {unit}/s"
          f" {night:6.0f} s")
    return result


def net(model, batches, mode):
    with mode():
        for x in batches:
            model(x)


sheets = timeit("generate (the scanner)", lambda: [
    summer_card(i)[1] for i in range(100)],
    100, "cards")
crops = timeit("crop", lambda: [
    crop_boxes(f)[0] for f in sheets], 100, "cards")
all_ = torch.cat(crops)
n = len(all_)
total["digits"] = CARDS * n / 100

one = [x[None] for x in all_]
inf, hundred = torch.inference_mode, [all_]
with_g, without = torch.enable_grad, torch.no_grad
for name, model, batches, mode in [
        ("one box at a time", house, one, inf),
        ("one card at a time", house, crops, inf),
        ("a hundred cards, with graph", house, hundred, with_g),
        ("a hundred cards, no_grad", house, hundred, without),
        ("a hundred cards, inference", house, hundred, inf),
        ("a hundred cards, int8", int8, hundred, inf)]:
    timeit(name, lambda: net(model, batches, mode),
           n, "digits", times=5)
