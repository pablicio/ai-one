import time

import numpy as np
import onnxruntime as ort

options = ort.SessionOptions()
options.intra_op_num_threads = 1      # one core, like a phone
photo = np.zeros((1, 3, 128, 128), dtype=np.float32)
for file in ("resnet.onnx", "resnet_int8.onnx",
             "mobilenetv3.onnx"):
    session = ort.InferenceSession(
        file, options, providers=["CPUExecutionProvider"])
    for _ in range(5):
        session.run(None, {"photo": photo})
    start = time.perf_counter()
    for _ in range(50):
        session.run(None, {"photo": photo})
    ms = (time.perf_counter() - start) / 50 * 1000
    print(f"{file:18} {ms:5.1f} ms per photo")
