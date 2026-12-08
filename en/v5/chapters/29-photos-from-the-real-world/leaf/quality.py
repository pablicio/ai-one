"""Photos from the real world: camera defects and the filter."""
import numpy as np
import torch
from PIL import Image, ImageDraw, ImageFilter

from data.camera import background
from leaf.dataset import MEAN, STD


def ruin(photo, kind, s):
    """The photo (HWC, uint8, 128 px) with a defect."""
    img = photo.astype(np.float32) / 255
    if kind == "dark":              # night, no flash
        img = img * 0.25 + s.normal(0, 0.03, img.shape)
    elif kind == "flash":           # blown out in the center
        y, x = np.mgrid[:128, :128]
        glow = np.exp(-((x - 64) ** 2 + (y - 60) ** 2) / 900)
        img = img * 1.3 + 0.8 * glow[..., None]
    elif kind == "blurry":          # the hand shook
        p = Image.fromarray(photo)
        p = p.filter(ImageFilter.GaussianBlur(3))
        img = np.asarray(p).astype(np.float32) / 255
    elif kind == "finger":          # the thumb on the lens
        p = Image.fromarray(photo)
        cx = s.integers(20, 108)
        ImageDraw.Draw(p).ellipse([cx - 40, 70, cx + 40, 170],
                                  fill=(214, 160, 130))
        p = p.filter(ImageFilter.GaussianBlur(2))
        img = np.asarray(p).astype(np.float32) / 255
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)


def not_leaf(s, kind):
    """A photo with no leaf: only the ground, or a colored blob."""
    if kind == "ground":
        img = background(s, str(s.choice(["soil", "litter"])))
    else:                           # the dog, say
        img = np.ones((256, 256, 3)) * s.uniform(0.2, 0.8, 3)
        img += 0.15 * s.normal(size=(256, 256, 3))
    img = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    return np.asarray(Image.fromarray(img).resize((128, 128),
                                                  Image.BOX))


def check(photo):
    """The reason to refuse the photo (HWC, uint8), or None. The
    thresholds come from the training photos: none is refused."""
    img = photo.astype(np.float32) / 255
    if img.mean() < 0.12:
        return "too dark"
    if (img.min(axis=2) > 0.9).mean() > 0.01:
        return "blown out"
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    if ((r > 0.6) & (r > g + 0.1) & (g > b)).mean() > 0.1:
        return "finger on the lens"
    c = img.mean(axis=2)            # the Laplacian: sharpness
    laplace = np.abs(4 * c[1:-1, 1:-1] - c[:-2, 1:-1]
                     - c[2:, 1:-1] - c[1:-1, :-2]
                     - c[1:-1, 2:])
    if laplace.mean() < 0.008:
        return "blurry"
    if ((g > r + 0.03) & (g > b)).mean() < 0.04:
        return "no leaf"
    return None


def tensors(photos):
    """HWC uint8 → N × 3 × 128 × 128, normalized."""
    x = torch.from_numpy(np.stack(photos)).permute(0, 3, 1, 2)
    mean = torch.tensor(MEAN).view(1, 3, 1, 1)
    std = torch.tensor(STD).view(1, 3, 1, 1)
    return (x.float() / 255 - mean) / std
