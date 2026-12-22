"""Модифицированный метод Эйлера."""
from .input import f, solve_ivp

ORDER = 2  # порядок точности метода


def modified_euler_step(x, y, h):
    """Один шаг модифицированного метода Эйлера."""
    #f=x-3*y
    yn = y + h * 0.5 * f(x,y)
    return y + h * f(x + h/2, yn)


def solve(h):
    """Решить задачу модифицированным методом Эйлера с шагом h."""
    return solve_ivp(modified_euler_step, h)
