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
    yk = y0
    y = []
    x = []
    for i in range(round((b - a) / h) + 1):
        xs = a + i * h
        y.append(yk)
        x.append(xs)
        yk = step(xs, yk, h)
    return x, y
