"""Coffee leaves and lesions, drawn upright."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

L = 256                         # side of the drawing, in pixels
YY, XX = np.mgrid[0:L, 0:L].astype(float)


def noise(s, scale):
    """Smooth blotches between −0.5 and 0.5."""
    n = L // scale + 2
    small = (s.random((n, n)) * 255).astype(np.uint8)
    img = Image.fromarray(small).resize((L, L), Image.BICUBIC)
    return np.asarray(img, float) / 255 - 0.5


def smooth(m, radius):
    """Blur a 0-to-1 mask."""
    m = (np.clip(m, 0, 1) * 255).astype(np.uint8)
    blur = ImageFilter.GaussianBlur(radius)
    img = Image.fromarray(m).filter(blur)
    return np.asarray(img, float) / 255


def paint(img, alpha, color):
    """Mix the color into the image, in the alpha proportion."""
    a = alpha[..., None]
    img[:] = img * (1 - a) + np.array(color) / 255 * a


def leaf(s):
    """A healthy leaf: color, opacity, tip and petiole."""
    length = s.uniform(0.62, 0.74) * L            # length
    width = length * s.uniform(0.42, 0.52)         # width
    curve = s.uniform(-0.06, 0.06) * length       # crooked vein
    t = np.linspace(0, 1, 160)                  # base → tip
    half = width / 2 * np.sin(np.pi * t ** 0.9) ** 0.7
    wave = np.sin(t * s.uniform(25, 40) + s.uniform(0, 6))
    half *= 1 + 0.025 * wave
    tip = t > 0.8
    half[tip] *= np.linspace(1, 0.08, tip.sum()) ** 1.3
    axis = L / 2 + curve * np.sin(np.pi * t)
    y = L / 2 + length / 2 - t * length             # base at the bottom
    left = np.stack([axis - half * s.uniform(0.9, 1.0), y], 1)
    right = np.stack([axis + half, y], 1)[::-1]
    outline = Image.new("L", (L, L))
    ImageDraw.Draw(outline).polygon(
        [tuple(p) for p in np.vstack([left, right])], fill=255)
    alpha = smooth(np.asarray(outline, float) / 255, 0.8)

    # u crosses the leaf; v rises from the base (0) to the tip (1)
    v = (L / 2 + length / 2 - YY) / length
    u = XX - (L / 2 + curve * np.sin(np.pi * np.clip(v, 0, 1)))
    green = np.array([38, 88, 36]) / 255
    color = green * s.uniform(0.85, 1.15) \
        + 0.05 * noise(s, 12)[..., None] \
        + 0.02 * noise(s, 3)[..., None]
    vein = np.exp(-(u / 1.3) ** 2) * (v < 0.97)
    step = s.uniform(0.06, 0.09) * length
    phase = (v * length - np.abs(u) * 0.8) % step
    laterals = np.exp(-np.minimum(phase, step - phase) ** 2) \
        * np.clip(1 - np.abs(u) / (width * 0.45), 0, 1)
    color = color + 0.17 * vein[..., None] \
        + 0.07 * laterals[..., None]
    side = np.tanh(u / (width * 0.25)) * s.choice([-1, 1])
    color = color * (1 + 0.12 * side)[..., None]
    shine = np.exp(-((u + width * 0.15) ** 2
                     + ((v - 0.6) * length) ** 2)
                   / (width * length * 0.15))
    color = color + 0.10 * shine[..., None]

    # the petiole, a little stem at the bottom
    base = (axis[0], y[0])
    end = (axis[0], y[0] + 16)
    stalk = Image.new("L", (L, L))
    ImageDraw.Draw(stalk).line([base, end], fill=255, width=4)
    stalk = np.asarray(stalk, float) / 255
    paint(color, stalk, (75, 105, 50))
    alpha = np.maximum(alpha, stalk)
    tip_xy = (axis[-1], y[-1])
    return np.clip(color, 0, 1), alpha, tip_xy, end


def blob(s, center, radius, crooked):
    """Normalized distance to an irregular blotch."""
    ang = np.arctan2(YY - center[1], XX - center[0])
    f = s.uniform(0, 6, 3)
    r = radius * (1 + crooked * (0.5 * np.sin(3 * ang + f[0])
                                 + 0.3 * np.sin(5 * ang + f[1])
                                 + 0.2 * np.sin(8 * ang + f[2])))
    return np.hypot(XX - center[0], YY - center[1]) / r


def lesion(color, inside, s, kind, center, size=1.0):
    """Draw a lesion and return its mask."""
    def disc(lim, radius):           # smooth blotch, only on the leaf
        return smooth((d < lim) * inside, radius)

    if kind == "rust":              # orange pustules
        d = blob(s, center, s.uniform(4, 9) * size, 0.35)
        paint(color, disc(2.2, 3) * 0.5, (190, 190, 70))
        core = (d < 1) & inside
        paint(color, smooth(core, 0.8) * inside, (220, 140, 30))
        dust = (s.random((L, L)) < 0.55) & core
        paint(color, dust * 0.4, (240, 175, 60))
    elif kind == "cercospora":      # brown eye, pale center
        d = blob(s, center, s.uniform(3.5, 7) * size, 0.12)
        paint(color, disc(2.0, 2.5) * 0.55, (185, 180, 55))
        core = (d < 1) & inside
        paint(color, smooth(core, 0.6) * inside, (115, 65, 35))
        paint(color, disc(0.55, 0.5), (205, 195, 175))
    elif kind == "leaf-miner":      # pale mine, dark edge
        d = blob(s, center, s.uniform(9, 17) * size, 0.6)
        core = (d < 1) & inside
        paint(color, smooth(core, 1.0) * inside, (170, 135, 85))
        edge = smooth(core & (d > 0.8), 0.7)
        paint(color, edge * 0.7, (105, 75, 45))
        paper = (s.random((L, L)) < 0.3) & core
        paint(color, paper * 0.25, (210, 190, 150))
    elif kind == "phoma":           # dark necrosis, at the edge
        d = blob(s, center, s.uniform(12, 22) * size, 0.5)
        core = (d < 1) & inside
        paint(color, disc(1.35, 2) * 0.6, (160, 150, 50))
        paint(color, smooth(core, 0.8) * inside, (50, 32, 22))
    elif kind == "sunscald":        # sunscald, bronzed
        d = blob(s, center, s.uniform(20, 32) * size, 0.4)
        core = (d < 1) & inside
        ramp = np.clip(1.25 - d, 0, 1) * inside
        paint(color, smooth(ramp, 4) * 0.85, (185, 165, 95))
    elif kind == "halo-blight":     # the new disease (ch. 31)
        d = blob(s, center, s.uniform(5, 9) * size, 0.3)
        paint(color, disc(2.6, 2) * 0.7, (215, 205, 60))
        core = (d < 1) & inside
        paint(color, smooth(core, 0.7) * inside, (80, 55, 30))
    return core


COUNTS = {"healthy": (0, 0), "rust": (3, 12),
          "cercospora": (2, 9), "leaf-miner": (1, 4),
          "phoma": (1, 3), "sunscald": (1, 2), "halo-blight": (2, 6)}


def draw(seed, kind, intensity=1.0):
    """The leaf of the seed, with the lesions of the requested kind."""
    s = np.random.default_rng(seed)
    color, alpha, tip, petiole = leaf(s)
    inside = alpha > 0.5
    places = np.argwhere(inside)
    if kind == "phoma":             # near the edge
        dist = np.hypot(*(places - places.mean(0)).T)
        places = places[dist > np.quantile(dist, 0.85)]
    dirt = s.random() < 0.3       # dirt is not disease
    for _ in range(s.integers(1, 6) if dirt else 0):
        y, x = places[s.integers(len(places))]
        d = blob(s, (x, y), s.uniform(1.5, 3), 0.2)
        dirty = smooth((d < 1) & inside, 0.6)
        paint(color, dirty * 0.5, (120, 110, 90))
    lo, hi = COUNTS[kind]
    n = 0
    if hi:
        draw_n = s.integers(lo, hi + 1)
        n = max(lo, round(draw_n * intensity))
    size = 0.6 + 0.4 * min(intensity, 1.5)
    lesions = []
    for _ in range(n):
        y, x = places[s.integers(len(places))]
        m = lesion(color, inside, s, kind, (x, y), size)
        if m.any():
            lesions.append(m)
    return {"color": color, "alpha": alpha, "lesions": lesions,
            "tip": tip, "petiole": petiole}
