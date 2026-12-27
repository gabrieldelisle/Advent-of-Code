def round(x: float) -> float:
    xint = int(x)
    if x - xint > 0.5:
        xint += 1
    return xint
