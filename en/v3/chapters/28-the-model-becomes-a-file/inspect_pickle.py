"""Read what a pickle would import, without loading it."""
import pickletools

# what a scikit-learn model usually needs
EXPECTED = {"sklearn", "numpy", "scipy"}
LOOSE = {"builtins.slice", "functools.partial"}


def imported(data):
    """The names the pickle asks to import."""
    memo, recent, names = [], [], set()
    for op, arg, _ in pickletools.genops(data):
        if isinstance(arg, str):
            recent.append(arg)
        elif op.name in ("BINGET", "LONG_BINGET"):
            recent.append(memo[arg])
        if op.name == "MEMOIZE":
            memo.append(recent[-1] if recent else None)
        if op.name == "STACK_GLOBAL":
            names.add(".".join(recent[-2:]))
        elif op.name == "GLOBAL":
            names.add(arg.replace(" ", "."))
    return names


def outside_expected(names):
    """The names that are not from what a model usually uses."""
    return sorted(n for n in names if n not in LOOSE
                  and n.split(".")[0] not in EXPECTED)
