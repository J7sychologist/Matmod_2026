"""Метод Эйлера."""
from .input import f, solve_ivp


def euler_step(x, y, h):
    """Один шаг метода Эйлера."""
    raise NotImplementedError


def solve():
    """Решить задачу методом Эйлера."""
    return solve_ivp(euler_step)