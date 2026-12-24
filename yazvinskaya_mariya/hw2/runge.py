from . import input as i


def runge_delta(a, b, k):
    return abs(b - a) / (2 ** k - 1)


def runge_split(s, k):
    h = i.h
    n = 0
    y = s(h)[1][-1]
    while True:
        z = s(h / 2)[1][-1]
        d = runge_delta(y, z, k)
        if d < i.eps:
            return n, h, d
        h /= 2
        n += 1
        y = z
