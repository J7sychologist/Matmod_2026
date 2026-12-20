"""Входные данные задачи Коши."""
import numpy as np

# Заполните:
a = 0  # левая граница отрезка
b = 1  # правая граница отрезка
h = 0.1  # начальный шаг сетки
y0 = 2  # начальное условие y(a)
eps = 1.0e-07  # точность по правилу Рунге


def f(x, y):
    yk = x - 3 * y
    return yk


def solve_ivp(step, h):
    x = np.arange(a, b, h)
    yk = y0
    y = []
    for i in x:
        y.append((i - yk) / 3)
        yk = step(yk, i, h)
    return x, y
