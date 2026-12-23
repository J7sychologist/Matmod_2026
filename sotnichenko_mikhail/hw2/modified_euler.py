"""Модифицированный метод Эйлера."""
from .input import f, solve_ivp

ORDER = 2


def modified_euler_step(x, y, h):
    y_half = y + (h / 2) * f(x, y)
    return y + h * f(x + h / 2, y_half)


def solve(h):
    return solve_ivp(modified_euler_step, h)