"""Метод Рунге-Кутты 4-го порядка."""
from .input import f, solve_ivp

ORDER = 4


def rk4_step(x, y, h):
    k1 = f(x, y)
    k2 = f(x + 0.5*h, y + 0.5*h*k1)
    k3 = f(x + 0.5*h, y + 0.5*h*k2)
    k4 = f(x + h, y + h*k3)
    return y + h * (k1 + 2*k2 + 2*k3 + k4)/6


def solve(h):
    return solve_ivp(rk4_step, h)