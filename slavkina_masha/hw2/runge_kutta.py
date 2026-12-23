"""Метод Рунге-Кутты 4-го порядка."""
from .input import f, solve_ivp

ORDER = 4  # порядок точности метода


def rk4_step(x, y, h):
    """Один шаг метода Рунге-Кутты 4-го порядка."""
    k1 = f(x, y)
    k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2)
    k4 = f(x + h, y + h * k3)
    return y + (h/6) * (k1 + k2 * 2 + k3 * 2 + k4)


def solve(h):
    """Решить задачу методом Рунге-Кутты 4-го порядка с шагом h."""
    return solve_ivp(rk4_step, h)
