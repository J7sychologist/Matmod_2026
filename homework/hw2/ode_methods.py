"""HW2 — реализуйте три метода решения задачи Коши.

Подсказка: как это устроено, показано в классном примере
classwork/cw1 (euler.py, modified_euler.py, runge_kutta.py).
Разрешённые библиотеки: numpy, matplotlib.
"""


def euler_step(f, x, y, h):
    """Один шаг метода Эйлера:
    y_next = y + h * f(x, y).
    """
    raise NotImplementedError("реализуйте метод Эйлера")


def modified_euler_step(f, x, y, h):
    """Один шаг модифицированного метода Эйлера (с пересчётом):
    k1 = f(x, y)
    k2 = f(x + h, y + h * k1)
    y_next = y + h / 2 * (k1 + k2)
    """
    raise NotImplementedError("реализуйте модифицированный метод Эйлера")


def rk4_step(f, x, y, h):
    """Один шаг метода Рунге-Кутты 4-го порядка:
    k1 = f(x, y)
    k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2)
    k4 = f(x + h, y + h * k3)
    y_next = y + h / 6 * (k1 + 2*k2 + 2*k3 + k4)
    """
    raise NotImplementedError("реализуйте метод Рунге-Кутты 4-го порядка")
