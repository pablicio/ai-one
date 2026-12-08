import torch


def loss(w, x):
    return torch.tanh(w * x).sum() ** 2


for dtype in (torch.float32, torch.float64):
    torch.manual_seed(0)
    w = torch.randn(1000, dtype=dtype, requires_grad=True)
    x = torch.randn(1000, dtype=dtype)
    loss(w, x).backward()
    analytic = w.grad[0].item()
    with torch.no_grad():                   # without building a graph
        h = 1e-6
        plus, minus = w.clone(), w.clone()
        plus[0] += h
        minus[0] -= h
        dif = loss(plus, x) - loss(minus, x)
        num = (dif / (2 * h)).item()
    rel = abs(analytic - num) / abs(analytic)
    print(f"{str(dtype):13}: autograd {analytic:.6f},"
          f" numerical {num:.6f}, rel. diff. {rel:.0e}")
