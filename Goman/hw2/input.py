a, b, h = 0.0, 1.0, 0.1
y0, eps = 2.0, 1e-7


def f(x, y):
    return x - 3 * y


def solve_ivp(step, h):
    n = round((b - a) / h)
    xs = [a + i * h for i in range(n + 1)]
    y = y0
    ys = [y]
    add = ys.append
    for x in xs[:-1]:
        y = step(x, y, h)
        add(y)
    return xs, ys
