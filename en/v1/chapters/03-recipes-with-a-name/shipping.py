import math


def package_weight(n):
    # 200 g box, plus 230 g per record (sleeve and plastic)
    return 200 + 230 * n


def shipping(weight):
    if weight <= 300:
        return 18.00
    elif weight <= 1000:
        return 24.50
    elif weight <= 2000:
        return 31.00
    else:
        extra_kilos = math.ceil((weight - 2000) / 1000)
        return 31.00 + 6.50 * extra_kilos
