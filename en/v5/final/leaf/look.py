"""Where the network looks: Grad-CAM, by hand."""
import torch
from torch import nn


def gradcam(net, layer, x, cls=None):
    """The map of each photo in batch x, from 0 to 1, at the
    photo's size. With no `cls`, it explains the one the network chose."""
    stored = {}

    def on_forward(module, input, output):
        stored["A"] = output
        output.register_hook(lambda g: stored.update(G=g))

    hook = layer.register_forward_hook(on_forward)
    net.eval()
    scores = net(x)
    hook.remove()
    if cls is None:
        cls = scores.argmax(dim=1)
    net.zero_grad()
    scores[torch.arange(len(x)), cls].sum().backward()
    A, G = stored["A"], stored["G"]        # N × K × h × w
    alpha = G.mean(dim=(2, 3), keepdim=True)     # N × K × 1 × 1
    cam = torch.relu((alpha * A).sum(dim=1))    # N × h × w
    cam = nn.functional.interpolate(cam[:, None],
                                    size=x.shape[-2:],
                                    mode="bilinear")[:, 0]
    largest = cam.flatten(1).max(dim=1).values
    return (cam / (largest.view(-1, 1, 1) + 1e-8)).detach()
