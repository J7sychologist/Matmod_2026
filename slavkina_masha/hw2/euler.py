"""Метод Эйлера."""
from .input import f, solve_ivp

ORDER = 1  # порядок точности метода


def euler_step(x, y, h):
    """Один шаг метода Эйлера."""
    #f=x-3*y
    return y + h * f(x,y)


def solve(h):
    """Решить задачу методом Эйлера с шагом h."""
    return solve_ivp(euler_step, h)
