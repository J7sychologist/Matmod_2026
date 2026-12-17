"""HW2 — реализуйте три метода решения задачи Коши.

Подсказка: как это устроено, показано в презентации и классном примере
classwork/cw1 (euler.py, modified_euler.py, runge_kutta.py).
Разрешённые библиотеки: numpy, matplotlib.
"""


def euler_step(f, x, y, h):
    """Один шаг метода Эйлера"""
    raise NotImplementedError("реализуйте метод Эйлера")


def modified_euler_step(f, x, y, h):
    """Один шаг модифицированного метода Эйлера (с пересчётом)"""
    raise NotImplementedError("реализуйте модифицированный метод Эйлера")


def rk4_step(f, x, y, h):
    """Один шаг метода Рунге-Кутты 4-го порядка"""
    raise NotImplementedError("реализуйте метод Рунге-Кутты 4-го порядка")
