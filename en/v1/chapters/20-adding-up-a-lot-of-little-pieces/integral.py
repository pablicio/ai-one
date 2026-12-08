def riemann(f, a, b, n):
    # n rectangles, with the height taken at the start of each one
    width = (b - a) / n
    total = 0
    for i in range(n):
        total += f(a + i * width) * width
    return total


def trapezoid(f, a, b, n):
    width = (b - a) / n
    total = 0
    for i in range(n):
        left = f(a + i * width)
        right = f(a + (i + 1) * width)
        total += (left + right) / 2 * width
    return total
