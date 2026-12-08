"""The pretrained weights the book uses, downloaded once."""
from torchvision import models
from torchvision.models import detection

WEIGHTS = [
    (models.resnet18, "IMAGENET1K_V1"),
    (models.mobilenet_v3_small, "IMAGENET1K_V1"),
    (models.efficientnet_b0, "IMAGENET1K_V1"),
    (detection.fasterrcnn_mobilenet_v3_large_fpn, "COCO_V1"),
]

for constructor, weights in WEIGHTS:
    model = constructor(weights=weights)
    n = sum(p.numel() for p in model.parameters())
    print(f"{constructor.__name__:34} {n:>11,} parameters")
