"""HW0 — классный пример.

I = интеграл от 2 до 5 dx/ln(x).
Методы левых, правых и средних прямоугольников; число разбиений
подбирается по правилу Рунге, eps = 0.001.

Запуск из корня репозитория:
    python -m homework.hw0
"""
import numpy as np

from .rectangles import left_rect, mid_rect, right_rect, runge


def main():
    f = lambda x: 1.0 / np.log(x)
    a, b = 2.0, 5.0
    n0, eps = 5, 1e-3

    # Эталон для сравнения: средние прямоугольники с очень большим n.
    reference = mid_rect(f, a, b, 10 ** 6)

    print("HW0: I = интеграл от 2 до 5 dx/ln(x), eps = 0.001, n0 = 5")
    print(f"Эталон (средние прямоугольники, n = 10^6): {reference:.6f}")
    print()

    methods = [
        ("Левые прямоугольники   (p=1)", left_rect, 1),
        ("Правые прямоугольники  (p=1)", right_rect, 1),
        ("Средние прямоугольники (p=2)", mid_rect, 2),
    ]
    for title, method, p in methods:
        n, value, delta = runge(method, f, a, b, n0, eps, p)
        err = abs(value - reference)
        print(f"{title}: n = {n:4d}, I = {value:.6f}, "
              f"delta = {delta:.2e}, |I - эталон| = {err:.2e}")


if __name__ == "__main__":
    main()
