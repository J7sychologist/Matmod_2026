"""Модифицированный метод Эйлера."""
from .input import f, solve_ivp

ORDER = 2


def modified_euler_step(x, y, h):
    y_half = y + 0.5*h*f(x, y)
    return y + h * f(x + 0.5*h, y_half)


def solve(h):
    return solve_ivp(modified_euler_step, h)