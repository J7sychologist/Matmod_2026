"""Метод Эйлера."""
from .input import f, solve_ivp

ORDER = 1


def euler_step(x, y, h):
    return y + h * f(x, y)


def solve(h):
    return solve_ivp(euler_step, h)