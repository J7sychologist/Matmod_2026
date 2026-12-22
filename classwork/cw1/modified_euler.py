"""Модифицированный метод Эйлера."""
from .input import f, solve_ivp


def modified_euler_step(x, y, h):
    """Один шаг модифицированного метода Эйлера."""
    raise NotImplementedError


def solve():
    """Решить задачу модифицированным методом Эйлера."""
    return solve_ivp(modified_euler_step)