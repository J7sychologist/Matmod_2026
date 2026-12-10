"""HW1 — реализуйте три метода прямоугольников.

Подсказка: как это устроено, показано в классном примере
homework/hw0/rectangles.py. Разрешённые библиотеки: numpy, matplotlib.
"""
import numpy as np


def left_rect(f, a, b, n):
    """Левые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 0..n-1."""
    h = (a - b)/n
    x = np.arange(a, b, h)
    integral_left = h * np.sum(f(x))
    return integral_left


def right_rect(f, a, b, n):
    """Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
    h = (a - b)/n
    x = np.arange(a + h, b + h, h)
    integral_right = h * np.sum(f(x))
    return integral_right

def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(середин разбиений)."""
    h = (a - b)/n
    x = np.arange(a + h / 2, b + h / 2, h)
    integral_mid = h * np.sum(f(x))
    return integral_mid

