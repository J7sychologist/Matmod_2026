"""Расчётные функции — отдельным файлом, вывод — в __main__.py."""
import numpy as np


def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(серёд разбиений)."""
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    return (b - a) / n * f(x).sum()
