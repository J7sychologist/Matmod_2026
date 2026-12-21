from .input import h as h_start, eps


def runge_delta(y_h, y_h2, order):
    return abs(y_h2 - y_h) / (2 ** order - 1)


def runge_split(solve, order):
    h = h_start
    n = 0
    y = solve(h)[1][-1]
    while True:
        h /= 2
        n += 1
        y2 = solve(h)[1][-1]
        d = runge_delta(y, y2, order)
        if d < eps: return n, h, d
        y = y2



