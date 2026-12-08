
import numpy as np


def left_rect(f, a, b, n):
    x = np.linspace(a, b, n + 1)[:-1]
    return (b - a) / n * f(x).sum()


def right_rect(f, a, b, n):
    x = np.linspace(a, b, n + 1)[1:]
    return (b - a) / n * f(x).sum()


def mid_rect(f, a, b, n):
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    return (b - a) / n * f(x).sum()
