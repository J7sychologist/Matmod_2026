"""Методы прямоугольников и правило Рунге (классный пример HW0)."""
import numpy as np


def left_rect(f, a, b, n):
    """Левые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 0..n-1."""
    x = np.linspace(a, b, n + 1)[:-1]
    return (b - a) / n * f(x).sum()


def right_rect(f, a, b, n):
    """Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
    x = np.linspace(a, b, n + 1)[1:]
    return (b - a) / n * f(x).sum()


def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(серёд разбиений)."""
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    return (b - a) / n * f(x).sum()


def runge(method, f, a, b, n0, eps, p):
    """Подбор числа разбиений по правилу Рунге.

    Удваиваем n, пока delta = theta * |I_2n - I_n| > eps, где
    theta = 1 / (2^p - 1) и p — порядок точности метода:
    p = 1 для левых/правых прямоугольников, p = 2 для средних.

    Возвращает (n, I_n, delta): итоговое число разбиений, результат
    и оценку погрешности.
    """
    theta = 1.0 / (2.0 ** p - 1.0)
    n = n0
    i_n = method(f, a, b, n)
    while True:
        i_2n = method(f, a, b, 2 * n)
        delta = theta * abs(i_2n - i_n)
        if delta <= eps:
            return 2 * n, i_2n, delta
        n *= 2
        i_n = i_2n
