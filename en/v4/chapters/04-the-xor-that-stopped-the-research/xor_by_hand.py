def step(total):
    return 1 if total > 0 else 0


def net(x1, x2):
    h1 = step(x1 + x2 - 0.5)       # OR: at least one on
    h2 = step(x1 + x2 - 1.5)       # AND: both on
    output = step(h1 - h2 - 0.5)    # OR, but not AND
    return h1, h2, output


if __name__ == "__main__":
    print("x1 x2   h1 h2   output")
    for x1 in (0, 1):
        for x2 in (0, 1):
            h1, h2, s = net(x1, x2)
            print(f" {x1}  {x2}    {h1}  {h2}     {s}")
