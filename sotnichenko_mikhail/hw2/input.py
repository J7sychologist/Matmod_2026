"""Входные данные задачи Коши."""
import numpy as np

a = 0.0
b = 1.0
h = 0.1
y0 = 2.0
eps = 1e-4


def f(x, y):
    return x - 3.0 * y


def solve_ivp(step, h):
    n = round((b - a) / h)
    xs = [a + i * h for i in range(n + 1)]
    ys = [y0]
    y = y0
    for i in range(n):
        y = step(xs[i], y, h)
        ys.append(y)
    return xs, ys