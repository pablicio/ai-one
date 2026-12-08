"""An automatic-derivative engine, one number at a time."""
import math


class Value:
    """A number that remembers where it came from and knows how to differentiate."""

    def __init__(self, data, children=()):
        self.data = float(data)
        self.grad = 0.0                # dL/d(this value)
        self._children = children      # who produced it
        self._backward = lambda: None  # takes the grad to the children

    def __repr__(self):
        return f"Value({self.data:.4f}, grad={self.grad:.4f})"

    @staticmethod
    def _v(x):
        return x if isinstance(x, Value) else Value(x)

    def __add__(self, other):
        other = Value._v(other)
        out = Value(self.data + other.data, (self, other))

        def backward():                # addition passes through unchanged
            self.grad += out.grad
            other.grad += out.grad
        out._backward = backward
        return out

    def __mul__(self, other):
        other = Value._v(other)
        out = Value(self.data * other.data, (self, other))

        def backward():                # each side takes the other
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = backward
        return out

    def _unary(self, f, df):           # f and its derivative
        out = Value(f(self.data), (self,))

        def backward():
            self.grad += df(self.data, out.data) * out.grad
        out._backward = backward
        return out

    def __pow__(self, k):              # k is an ordinary number
        return self._unary(lambda x: x ** k,
                           lambda x, y: k * x ** (k - 1))

    def tanh(self):
        return self._unary(math.tanh, lambda x, y: 1 - y * y)

    def relu(self):
        return self._unary(lambda x: max(0.0, x),
                           lambda x, y: float(x > 0))

    def backward(self):
        """Order the graph and pass the gradients backward."""
        order, seen = [], set()

        def visit(v):
            if v not in seen:
                seen.add(v)
                for c in v._children:
                    visit(c)
                order.append(v)        # after the children
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            v._backward()

    def __neg__(self): return self * -1
    def __sub__(self, o): return self + (-Value._v(o))
    def __truediv__(self, o): return self * Value._v(o) ** -1
    def __radd__(self, o): return self + o
    def __rmul__(self, o): return self * o
    def __rsub__(self, o): return Value._v(o) - self
