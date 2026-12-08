"""Parameters and multiplications of the A2 architectures."""
import torch
from torch import nn
from torchvision import models
from torchvision.models import detection

from leaf.cost import multiplications, parameters
from leaf.networks import lenet
from leaf.unet import UNet
from leaf.yolo import MiniYolo

# (kernel, channels, stride) of each convolution; "M", a pooling
YOLO_V1 = [(7, 64, 2), "M", (3, 192, 1), "M",
           (1, 128, 1), (3, 256, 1), (1, 256, 1), (3, 512, 1),
           "M", *[(1, 256, 1), (3, 512, 1)] * 4,
           (1, 512, 1), (3, 1024, 1), "M",
           *[(1, 512, 1), (3, 1024, 1)] * 2,
           (3, 1024, 1), (3, 1024, 2), *[(3, 1024, 1)] * 2]


def yolo_v1(S=7, B=2, C=20):
    """The 24 convolutions and the 2 dense layers of 2016, no tricks."""
    layers, c = [], 3
    for item in YOLO_V1:
        if item == "M":
            layers.append(nn.MaxPool2d(2))
            continue
        k, out, stride = item
        layers += [nn.Conv2d(c, out, k, stride, k // 2),
                   nn.LeakyReLU(0.1)]
        c = out
    return nn.Sequential(
        *layers, nn.Flatten(), nn.Linear(S * S * 1024, 4096),
        nn.LeakyReLU(0.1),
        nn.Linear(4096, S * S * (5 * B + C)))


def valid_pair(input, output):
    return nn.Sequential(
        nn.Conv2d(input, output, 3), nn.ReLU(),
        nn.Conv2d(output, output, 3), nn.ReLU())


class UNet2015(nn.Module):
    """The original: no padding, the 572 photo gives 388."""

    def __init__(self, classes=2):
        super().__init__()
        c = [64, 128, 256, 512, 1024]
        self.down = nn.ModuleList(
            [valid_pair(e, s)
             for e, s in zip([1] + c[:3], c[:4])])
        self.bottom = valid_pair(c[3], c[4])
        self.up = nn.ModuleList(
            [nn.ConvTranspose2d(c[i + 1], c[i], 2, stride=2)
             for i in (3, 2, 1, 0)])
        self.join = nn.ModuleList(
            [valid_pair(2 * c[i], c[i])
             for i in (3, 2, 1, 0)])
        self.out = nn.Conv2d(c[0], classes, 1)

    def forward(self, x):
        saved = []
        for layer in self.down:
            x = layer(x)
            saved.append(x)
            x = nn.functional.max_pool2d(x, 2)
        x = self.bottom(x)
        for up, join, g in zip(self.up, self.join,
                               reversed(saved)):
            x = up(x)
            a = (g.shape[-1] - x.shape[-1]) // 2  # the middle
            g = g[..., a:a + x.shape[-2], a:a + x.shape[-1]]
            x = join(torch.cat([g, x], dim=1))
        return self.out(x)


def transposes(net, x):
    """The multiplications of the transposed convolutions."""
    total = 0

    def count(layer, input, _):
        nonlocal total
        total += input[0].numel() * layer.weight[0].numel()

    hooks = [c.register_forward_hook(count)
             for c in net.modules()
             if isinstance(c, nn.ConvTranspose2d)]
    with torch.no_grad():
        net.eval()(x)
    for g in hooks:
        g.remove()
    return total


none = {"weights": None, "weights_backbone": None}
googlenet = models.googlenet(aux_logits=False,
                             init_weights=False)
faster = detection.fasterrcnn_resnet50_fpn(**none)
faster_book = detection.fasterrcnn_mobilenet_v3_large_fpn(
    num_classes=6, **none)
NETS = [
    ("LeNet-5", lenet(), 1, 32),
    ("AlexNet", models.alexnet(), 3, 224),
    ("VGG-16", models.vgg16(), 3, 224),
    ("GoogLeNet", googlenet, 3, 224),
    ("ResNet-18", models.resnet18(), 3, 224),
    ("ResNet-50", models.resnet50(), 3, 224),
    ("MobileNetV3-S", models.mobilenet_v3_small(), 3, 224),
    ("EfficientNet-B0", models.efficientnet_b0(), 3, 224),
    ("YOLO v1", yolo_v1(), 3, 448),
    ("mini-YOLO (24)", MiniYolo(torch.ones(3, 2)), 3, 256),
    ("U-Net 2015", UNet2015(), 1, 572),
    ("U-Net (27)", UNet(), 3, 256),
    ("Faster R50-FPN", faster, 3, 0),
    ("Faster (25)", faster_book, 3, 0)]
print(f"{'network':16} {'input':>9} {'parameters':>12}"
      f" {'multiplications':>16}  output")
for name, net, channels, side in NETS:
    p = parameters(net)
    if not side:            # the cost depends on the proposals
        print(f"{name:16} {'—':>9} {p:12,} {'—':>16}")
        continue
    x = torch.zeros(1, channels, side, side)
    m = multiplications(net, x) + transposes(net, x)
    with torch.no_grad():
        shape = "×".join(map(str, net.eval()(x).shape[1:]))
    print(f"{name:16} {side:>4}×{side:<4} {p:12,} {m:16,}"
          f"  {shape}")
