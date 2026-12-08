import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 0])                     # exclusive or

w, b = np.zeros(2), 0.0
seen = {}
for pass_ in range(1, 101):
    errors = 0
    for xi, yi in zip(X, y):
        predicted = 1 if xi @ w + b > 0 else 0
        if predicted != yi:
            w += (yi - predicted) * xi
            b += yi - predicted
            errors += 1
    print(f"pass {pass_}: {errors} errors, w={w}, b={b:g}")
    state = (*w, b)
    if state in seen:
        print(f"the same state as pass {seen[state]}:"
              " from here on, everything repeats")
        break
    seen[state] = pass_
