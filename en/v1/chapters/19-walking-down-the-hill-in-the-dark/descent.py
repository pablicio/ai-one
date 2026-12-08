import matplotlib.pyplot as plt


def error(x):
    return (x - 3) ** 2


def derivative(x):
    return 2 * (x - 3)


plt.figure(figsize=(6, 3.5))
for eta, style in [(0.1, "-"), (1.1, "--")]:
    x = 0.0
    errors = []
    for step in range(1, 21):
        x = x - eta * derivative(x)
        errors.append(error(x))
        if step <= 4 or step == 20:
            print(f"eta {eta}  step {step:2d}  x = {x:10.4f}"
                  f"  error = {error(x):12.4f}")
    plt.plot(range(1, 21), errors, linestyle=style,
             label=f"η = {eta}")
plt.yscale("log")
plt.xlabel("step")
plt.ylabel("error (log scale)")
plt.legend()
plt.savefig("descida.png", dpi=300, bbox_inches="tight")
