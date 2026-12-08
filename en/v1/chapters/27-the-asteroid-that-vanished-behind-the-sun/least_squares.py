def loss(pairs, a, b):
    # the mean squared error of the line y = a x + b
    return sum((a * x + b - y) ** 2
               for x, y in pairs) / len(pairs)


def gradient(pairs, a, b):
    # the partial derivatives of the loss with respect to a and b
    n = len(pairs)
    da = sum(2 * (a * x + b - y) * x for x, y in pairs) / n
    db = sum(2 * (a * x + b - y) for x, y in pairs) / n
    return da, db


def descent(pairs, eta, steps):
    # starts from a = b = 0 and walks against the gradient
    a, b = 0.0, 0.0
    history = []
    for _ in range(steps):
        da, db = gradient(pairs, a, b)
        a, b = a - eta * da, b - eta * db
        history.append(loss(pairs, a, b))
    return a, b, history


def closed_form(pairs):
    # the point at which the two partial derivatives are zero
    n = len(pairs)
    mx = sum(x for x, _ in pairs) / n
    my = sum(y for _, y in pairs) / n
    a = (sum((x - mx) * (y - my) for x, y in pairs)
         / sum((x - mx) ** 2 for x, _ in pairs))
    return a, my - a * mx
