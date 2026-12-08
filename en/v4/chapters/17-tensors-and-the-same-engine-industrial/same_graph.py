import numpy as np
import torch

from engine.value import Value

rng = np.random.default_rng(0)
W1, b1 = rng.normal(size=(3, 2)), rng.normal(size=3)
w2, b2 = rng.normal(size=3), rng.normal()
x, y = [0.5, -1.2], 1.0

# the engine of chapter 9
V1 = [[Value(v) for v in row] for row in W1]
c1 = [Value(v) for v in b1]
v2, c2 = [Value(v) for v in w2], Value(b2)
h = [(sum((w * xi for w, xi in zip(row, x)), b)).tanh()
     for row, b in zip(V1, c1)]
output = sum((w * hi for w, hi in zip(v2, h)), c2)
loss = (output - y) ** 2
loss.backward()

# PyTorch, in 64 bits
T1 = torch.tensor(W1, requires_grad=True)
d1 = torch.tensor(b1, requires_grad=True)
t2 = torch.tensor(w2, requires_grad=True)
d2 = torch.tensor(b2, dtype=torch.float64, requires_grad=True)
ht = torch.tanh(T1 @ torch.tensor(x, dtype=torch.float64) + d1)
loss_t = (t2 @ ht + d2 - y) ** 2
loss_t.backward()

print(f"loss: engine {loss.data:.10f},"
      f" PyTorch {loss_t.item():.10f}")
pairs = [(V1[i][j].grad, T1.grad[i, j].item())
         for i in range(3) for j in range(2)]
pairs += [(v.grad, g.item()) for v, g in zip(v2, t2.grad)]
pairs += [(c.grad, g.item()) for c, g in zip(c1, d1.grad)]
pairs.append((c2.grad, d2.grad.item()))
diff = max(abs(a - b) for a, b in pairs)
print(f"{len(pairs)} gradients; largest difference: {diff:.1e}")
print("dloss/dW1 by PyTorch:")
print(T1.grad.numpy().round(7))
