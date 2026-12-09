"""HW1 — реализуйте три метода прямоугольников.

Подсказка: как это устроено, показано в классном примере
homework/hw0/rectangles.py. Разрешённые библиотеки: numpy, matplotlib.
"""
import numpy as np

f = lambda x: 1.0 / x
a, b, n = 1.0, 9.0, 8
def left_rect(f, a, b, n):
    """Левые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 0..n-1."""
    h = (b - a) / n
    x = a + np.arange(n)*h

    return h * np.sum(f(x))


def right_rect(f, a, b, n):
    """Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
    h = (b - a) / n
    x = a + np.arange(1,n+1) * h
    return h * np.sum(f(x))



def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(серёд разбиений)."""
    h = (b - a) / n
    x = a + (np.arange(n) + 0.5) * h    
    return h * np.sum(f(x))