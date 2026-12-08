"""The camera: puts the leaf on a background and photographs."""
import numpy as np
from PIL import Image, ImageFilter

from data.drawing import L, noise, smooth


def background(s, kind):
    """What is behind the leaf."""
    if kind == "soil":
        color = np.array([105, 78, 55]) / 255
        img = color * s.uniform(0.85, 1.15) \
            + 0.10 * noise(s, 6)[..., None] \
            + 0.05 * noise(s, 2)[..., None]
    elif kind == "litter":         # out-of-focus leaves
        img = np.array([30, 60, 28]) / 255 \
            + 0.12 * noise(s, 24)[..., None] \
            * np.array([0.6, 1.0, 0.5])
    elif kind == "table":           # the lab bench
        img = np.array([62, 112, 178]) / 255 \
            + 0.025 * noise(s, 40)[..., None]
    else:
        raise ValueError(kind)
    return np.clip(img * np.ones((L, L, 3)), 0, 1)


def affine(angle, scale, shift):
    """Matrix A and vector b: output = A · input + b."""
    a = np.deg2rad(angle)
    A = scale * np.array([[np.cos(a), np.sin(a)],
                          [-np.sin(a), np.cos(a)]])
    center = np.array([L / 2, L / 2])
    b = center + np.asarray(shift) - A @ center
    return A, b


def transform(arr, A, b, method):
    """Apply the affine; Pillow asks for the inverse map."""
    inv = np.linalg.inv(A)
    c = -inv @ b
    coef = (*inv[0], c[0], *inv[1], c[1])
    img = Image.fromarray(arr)
    img = img.transform((L, L), Image.AFFINE, coef,
                        resample=method)
    return np.array(img)


def photograph(drawing, s, bg_kind, angle=0.0, scale=1.0,
               shift=(0, 0), light=1.0, tones=(1.0, 1.0, 1.0)):
    """The photo, the masks and the transformed points."""
    A, b = affine(angle, scale, shift)
    rgba = np.dstack([drawing["color"], drawing["alpha"]])
    rgba = (rgba * 255).astype(np.uint8)
    rgba = transform(rgba, A, b, Image.BICUBIC) / 255
    ids = np.zeros((L, L), np.uint8)       # 0 is no lesion
    for k, m in enumerate(drawing["lesions"], 1):
        ids[m] = k
    ids = transform(ids, A, b, Image.NEAREST)
    alpha = rgba[..., 3:]

    img = background(s, bg_kind)
    shadow = np.roll(smooth(alpha[..., 0], 5), (6, 5), (0, 1))
    img *= 1 - 0.35 * shadow[..., None]
    img = img * (1 - alpha) + rgba[..., :3] * alpha
    img = img * light * np.array(tones)
    img += s.normal(0, s.uniform(0.008, 0.02), img.shape)
    img = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    blur = ImageFilter.GaussianBlur(s.uniform(0, 0.7))
    photo = Image.fromarray(img).filter(blur)

    # mask: 0 background, 1 leaf, 2 lesion
    mask = (alpha[..., 0] > 0.5).astype(np.uint8)
    mask[(ids > 0) & (mask == 1)] = 2
    ids[mask != 2] = 0
    points = [A @ np.array(drawing[k]) + b
              for k in ("tip", "petiole")]
    return np.asarray(photo), mask, ids, points
