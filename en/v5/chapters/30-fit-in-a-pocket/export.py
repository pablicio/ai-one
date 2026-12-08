import logging
import os
import warnings

import onnxruntime as ort
import torch
from onnxruntime.quantization import (
    CalibrationDataReader, QuantType, quantize_static)
from onnxruntime.quantization.shape_inference import (
    quant_pre_process)
from torch import nn

from leaf.pocket import backbone
from leaf.dataset import Leaves
from leaf.borrowed import extract, train_head
from leaf.train import set_seed, batches

warnings.simplefilter("ignore")              # version warnings
logging.disable(logging.WARNING)
set_seed(0, cores=4)
train, valid = Leaves("train"), Leaves("validation")
x, y = next(iter(batches(valid, len(valid))))


class Calibrate(CalibrationDataReader):
    """A hundred training photos show the range of the values."""

    def __init__(self):
        photos, _ = next(iter(batches(train, 100)))
        self.list = iter([{"photo": f[None].numpy()}
                          for f in photos])

    def get_next(self):
        return next(self.list, None)


def accuracy(file):
    session = ort.InferenceSession(
        file, providers=["CPUExecutionProvider"])
    scores = session.run(None, {"photo": x.numpy()})[0]
    return (scores.argmax(axis=1) == y.numpy()).mean()


print("model                    MB   accuracy")
for name in ("ResNet-18", "MobileNetV3-S"):
    net, n = backbone(name)
    xt, yt = extract(net, train)
    head = train_head(xt, yt)
    complete = nn.Sequential(net, head).eval()
    base = name.split("-")[0].lower()
    torch.onnx.export(complete, torch.zeros(1, 3, 128, 128),
                      f"{base}.onnx", dynamo=False,
                      input_names=["photo"],
                      output_names=["scores"],
                      dynamic_axes={"photo": {0: "n"},
                                    "scores": {0: "n"}})
    quant_pre_process(f"{base}.onnx", f"{base}_pre.onnx")
    quantize_static(f"{base}_pre.onnx", f"{base}_int8.onnx",
                    Calibrate(), weight_type=QuantType.QInt8,
                    per_channel=True)
    for kind in ("", "_int8"):
        file = f"{base}{kind}.onnx"
        mb = os.path.getsize(file) / 1e6
        label = f"{name} {'int8' if kind else 'float32'}"
        print(f"{label:23} {mb:5.1f} {accuracy(file):8.1%}")
