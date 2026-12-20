
"""Методы решения задачи Коши и правило Рунге."""

import numpy as np


def f(x, y):
    return x - 3 * y


def euler(x, y, h):
    """Метод Эйлера."""
    return y + h * f(x, y)


def modified_euler(x, y, h):
    """Модифицированный метод Эйлера."""
    k1 = f(x, y)
    k2 = f(x + h, y + h * k1)

    return y + h * (k1 + k2) / 2


def runge_kutta(x, y, h):
    """Метод Рунге-Кутты 4-го порядка."""
    k1 = f(x, y)
    k2 = f(x + h / 2, y + h * k1 / 2)
    k3 = f(x + h / 2, y + h * k2 / 2)
    k4 = f(x + h, y + h * k3)

    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def solve_ivp(method, a, b, y0, n):
    """Решение задачи Коши на заданной сетке."""
    h = (b - a) / n

    x = np.linspace(a, b, n + 1)
    y = np.zeros(n + 1)
    y[0] = y0

    for i in range(n):
        y[i + 1] = method(x[i], y[i], h)

    return x, y


def runge(method, a, b, y0, n0, eps, p):
    """Подбор числа разбиений по правилу Рунге."""
    theta = 1.0 / (2.0 ** p - 1.0)

    n = n0
    x, y = solve_ivp(method, a, b, y0, n)

    while True:
        x2, y2 = solve_ivp(method, a, b, y0, 2 * n)

        delta = theta * np.max(np.abs(y2[::2] - y))

        if delta <= eps:
            return 2 * n, y2[-1], delta

        n *= 2
        y = y2


def print_table(title, method, a, b, y0, n):
    """Вывод таблицы значений."""
    x, y = solve_ivp(method, a, b, y0, n)

    print(title)
    print(f"{'x_n':>10} {'y_n':>15}")

    for xi, yi in zip(x, y):
        print(f"{xi:10.1f} {yi:15.8f}")

    print()


