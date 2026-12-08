def compute(x, w, b):
    a = w * x          # node ×: multiplication
    s = a + b          # node +: addition
    L = s ** 2         # node ²: square
    return a, s, L


x, w, b = 2.0, 0.5, -3.0

# forward: the values
a, s, L = compute(x, w, b)
print(f"forward: a = {a}, s = {s}, L = {L}")

# backward: each node multiplies what arrives by the local derivative
dL = 1.0                    # dL/dL
ds = dL * 2 * s             # d(s²)/ds = 2s
da = ds * 1.0               # d(a + b)/da = 1
db = ds * 1.0               # d(a + b)/db = 1
dw = da * x                 # d(w x)/dw = x
dx = da * w                 # d(w x)/dx = w
print(f"backward: dL/ds = {ds}, dL/da = {da}")
print(f"          dL/dw = {dw}, dL/dx = {dx}, dL/db = {db}")


def numerical(f, v, h=1e-6):
    """The central numerical derivative of f at the point v."""
    return (f(v + h) - f(v - h)) / (2 * h)


nw = numerical(lambda v: compute(x, v, b)[2], w)
nx = numerical(lambda v: compute(v, w, b)[2], x)
nb = numerical(lambda v: compute(x, w, v)[2], b)
print(f"numerical: dL/dw = {nw:.6f}, dL/dx = {nx:.6f},"
      f" dL/db = {nb:.6f}")
