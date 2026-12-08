
"""HW1 — методы прямоугольников.

I = интеграл от 1 до 9 dx/x.

Вычисление интеграла тремя методами при n = 8.
Абсолютная и относительная погрешности.
"""

import numpy as np

from .rectangles import left_rect, mid_rect, right_rect


def main():
    f = lambda x: 1.0 / x
    a, b = 1.0, 9.0
    n = 8

    exact = 2.1972

    print("HW1: I = интеграл от 1 до 9 dx/x, n = 8")
    print(f"Точное значение: {exact:.4f}")
    print()

    methods = [
        ("Левые прямоугольники", left_rect),
        ("Правые прямоугольники", right_rect),
        ("Средние прямоугольники", mid_rect)
    ]

    for title, method in methods:
        value = method(f, a, b, n)
        abs_error = abs(value - exact)
        rel_error = abs_error / exact

        print(f"{title}:")
        print(f"Приближённое значение: {value:.4f}")
        print(f"Абсолютная погрешность: {abs_error:.4f}")
        print(f"Относительная погрешность: {rel_error:.4f}")
        print()


if __name__ == "__main__":
    main()
