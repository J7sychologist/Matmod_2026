
"""Модифицированный метод Эйлера."""
from .input import f, solve_ivp

ORDER = 2  # порядок точности метода


def modified_euler_step(x, y, h):
    """Один шаг модифицированного метода Эйлера."""
    k1 = f(x, y)
    k2 = f(x + h, y + h * k1)
    return y + h * (k1 + k2) / 2


def solve(h):
    """Решить задачу модифицированным методом Эйлера с шагом h."""
    return solve_ivp(modified_euler_step, h)
