"""ImageNet backbones, light and heavy."""
from torch import nn
from torchvision.models import (
    EfficientNet_B0_Weights, MobileNet_V3_Small_Weights,
    ResNet18_Weights, efficientnet_b0, mobilenet_v3_small,
    resnet18)

from leaf.borrowed import Renormalize


def backbone(name):
    """(network: photo → features, how many there are)."""
    if name == "ResNet-18":
        net = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
        net.fc = nn.Identity()
        n = 512
    elif name == "MobileNetV3-S":
        weights = MobileNet_V3_Small_Weights.IMAGENET1K_V1
        net = mobilenet_v3_small(weights=weights)
        net.classifier = nn.Identity()
        n = 576
    else:
        weights = EfficientNet_B0_Weights.IMAGENET1K_V1
        net = efficientnet_b0(weights=weights)
        net.classifier = nn.Identity()
        n = 1280
    return nn.Sequential(Renormalize(), net).eval(), n


BACKBONES = ("ResNet-18", "MobileNetV3-S", "EfficientNet-B0")
