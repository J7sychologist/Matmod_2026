"""Метод Рунге-Кутты 4-го порядка."""
from .input import f, solve_ivp

ORDER = 4  # порядок точности метода


def rk4_step(x, y, h):
    k1 = h * f(x, y)
    k2 = h * f(x + h / 2, y + k1 / 2)
    k3 = h * f(x + h / 2, y + k2 / 2)
    k4 = h * f(x + h, k3 + y)
    yk = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return yk


def solve(h):
    """Решить задачу методом Рунге-Кутты 4-го порядка с шагом h."""
    return solve_ivp(rk4_step, h)
