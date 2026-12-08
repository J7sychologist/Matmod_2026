"""Метод Рунге-Кутты 4-го порядка."""
from .input import f, solve_ivp


def rk4_step(x, y, h):
    """Один шаг метода Рунге-Кутты 4-го порядка."""
    raise NotImplementedError


def solve():
    """Решить задачу методом Рунге-Кутты 4-го порядка."""
    return solve_ivp(rk4_step)