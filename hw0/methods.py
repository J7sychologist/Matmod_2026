"""HW0: функции с расчётами.

Численное интегрирование f(x) = 1/ln(x) на отрезке [a, b] методами
левых, правых и средних прямоугольников + правило Рунге.

Правило оформления: здесь только функции с расчётами (без print);
порядок запуска и вывод — в __main__.py.
"""

import numpy as np


def f(x):
    """Подынтегральная функция f(x) = 1/ln(x)."""
    return 1.0 / np.log(x)


def left_rectangles(a, b, n):
    """Метод левых прямоугольников: высоты — f в левых концах отрезков."""
    x = np.linspace(a, b, n + 1)
    h = (b - a) / n
    return h * np.sum(f(x[:-1]))


def right_rectangles(a, b, n):
    """Метод правых прямоугольников: высоты — f в правых концах отрезков."""
    x = np.linspace(a, b, n + 1)
    h = (b - a) / n
    return h * np.sum(f(x[1:]))


def midpoint_rectangles(a, b, n):
    """Метод средних прямоугольников: высоты — f в серединах отрезков."""
    h = (b - a) / n
    # linspace гарантирует ровно n середин; np.arange из-за округления
    # чисел с плавающей точкой иногда даёт лишнюю точку (11 вместо 10)
    x = np.linspace(a + h / 2, b - h / 2, n)
    return h * np.sum(f(x))


def runge_error(i_2n, i_n, p):
    """Оценка погрешности по правилу Рунге: delta = theta * |I_2n - I_n|.

    p — порядок точности метода: 1 для левых/правых, 2 для средних.
    """
    theta = 1.0 / (2 ** p - 1)
    return theta * abs(i_2n - i_n)


def solve_with_runge(method, a, b, n_start, eps, p, max_doublings=50):
    """Считает интеграл методом `method`, удваивая n, пока delta <= eps.

    Возвращает (n, I, delta): итоговое число разбиений, результат
    и оценку погрешности этого результата.
    """
    n = n_start
    i_n = method(a, b, n)
    for _ in range(max_doublings):
        i_2n = method(a, b, 2 * n)
        delta = runge_error(i_2n, i_n, p)
        if delta <= eps:
            return 2 * n, i_2n, delta
        n, i_n = 2 * n, i_2n
    raise RuntimeError(
        "точность eps=%g не достигнута за %d удвоений" % (eps, max_doublings)
    )
