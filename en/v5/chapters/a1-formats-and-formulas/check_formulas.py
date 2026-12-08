"""The formulas from appendix A1 against PyTorch."""
import torch
from torch import nn

from leaf.cost import multiplications, parameters

draw = torch.Generator().manual_seed(5)


def draw_int(a, b):
    n = torch.randint(a, b + 1, (1,), generator=draw)
    return int(n)


def output(n, k, s, p, d=1):
    return (n + 2 * p - d * (k - 1) - 1) // s + 1


def transpose_output(m, k, s, p, e=0):
    return (m - 1) * s - 2 * p + k + e


cases = 0
NAMES = ["convolution output", "pooling output",
         "transpose output", "parameters", "multiplications"]
errors = dict.fromkeys(NAMES, 0)
while cases < 300:
    n, k, s = draw_int(8, 40), draw_int(1, 7), draw_int(1, 3)
    p, d, g = draw_int(0, k // 2), draw_int(1, 2), draw_int(1, 3)
    c, out = g * draw_int(1, 4), g * draw_int(1, 4)
    e = draw_int(0, s - 1)        # the transpose extras
    o = output(n, k, s, p, d)
    if o < 1:
        continue
    cases += 1
    x = torch.zeros(1, c, n, n)
    conv = nn.Conv2d(c, out, k, s, p, d, groups=g)
    pool = nn.MaxPool2d(k, s, p)
    trans = nn.ConvTranspose2d(c, out, k, s, p, e, groups=g)
    with torch.no_grad():
        errors["convolution output"] += conv(x).shape[-1] != o
        o_pool = output(n, k, s, p)
        errors["pooling output"] += (
            pool(x).shape[-1] != o_pool)
        o_trans = transpose_output(n, k, s, p, e)
        errors["transpose output"] += (
            trans(x).shape[-1] != o_trans)
    errors["parameters"] += (
        parameters(conv) != (k * k * c // g + 1) * out)
    errors["parameters"] += (
        parameters(trans) != k * k * c * out // g + out)
    m = k * k * c // g * out * o * o
    errors["multiplications"] += multiplications(conv, x) != m
print(f"{cases} layers drawn")
for name, n in errors.items():
    print(f"  {name:22} {n} errors")


def field(layers):
    """r and j, layer by layer, as in chapter 8."""
    r, j = 1, 1
    for k, s in layers:
        r, j = r + (k - 1) * j, j * s
    return r


def field_measured(layers, n=129):
    """The input pixels that move the middle pixel."""
    pieces = [nn.Conv2d(1, 1, k, s, bias=False)
              for k, s in layers]
    for piece in pieces:
        nn.init.ones_(piece.weight)
    x = torch.zeros(1, 1, n, n, requires_grad=True)
    y = nn.Sequential(*pieces)(x)
    mid = y.shape[-1] // 2
    y[0, 0, mid, mid].backward()
    rows = x.grad[0, 0].sum(dim=1).nonzero()
    return int(rows.max() - rows.min() + 1)


STACKS = [[(3, 1)] * 3,
          [(3, 1), (2, 2), (3, 1), (2, 2), (3, 1)],
          [(5, 1), (2, 2), (5, 1), (2, 2)],
          [(7, 2), (3, 2), (3, 1), (3, 1), (3, 2), (3, 1)]]
print("receptive field (kernel/stride): formula, measured")
for stack in STACKS:
    text = " ".join(f"{k}/{s}" for k, s in stack)
    r, measured = field(stack), field_measured(stack)
    print(f"  {text:24} {r:3} {measured:3}")

C, S = 64, 128
full = nn.Conv2d(C, S, 3, padding=1, bias=False)
separable = nn.Sequential(
    nn.Conv2d(C, C, 3, padding=1, groups=C, bias=False),
    nn.Conv2d(C, S, 1, bias=False))
ratio = parameters(separable) / parameters(full)
print(f"separable/full: {ratio:.4f};"
      f" 1/S + 1/9 = {1 / S + 1 / 9:.4f}")
