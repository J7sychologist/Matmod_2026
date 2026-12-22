"""Метод Рунге-Кутты 4-го порядка."""
from .input import f, solve_ivp

ORDER = 4  # порядок точности метода


def rk4_step(x, y, h):
    """Один шаг метода Рунге-Кутты 4-го порядка."""
    raise NotImplementedError


def solve(h):
    """Решить задачу методом Рунге-Кутты 4-го порядка с шагом h."""
    return solve_ivp(rk4_step, h)
