"""HW0: порядок запуска и вывода результатов.

Запуск из корня репозитория:

    python -m hw0
"""

from .methods import (
    left_rectangles,
    midpoint_rectangles,
    right_rectangles,
    solve_with_runge,
)

A = 2  # нижний предел интегрирования
B = 5  # верхний предел интегрирования
N0 = 5  # начальное число разбиений
EPS = 0.001  # требуемая точность
EXACT = 2.589425  # точное значение li(5) - li(2), посчитано заранее


def main():
    print(f"HW0: интеграл dx/ln(x) на отрезке [{A}, {B}], eps = {EPS}")
    print()

    methods = [
        ("левых", left_rectangles, 1),
        ("правых", right_rectangles, 1),
        ("средних", midpoint_rectangles, 2),
    ]
    for name, method, p in methods:
        n, i, delta = solve_with_runge(method, A, B, N0, EPS, p)
        print(f"Метод {name} прямоугольников (p = {p}):")
        print(f"  n = {n}, I = {i:.4f}, delta = {delta:.6f}")
        print()

    print(f"Точное значение (для сравнения): I = {EXACT}")


if __name__ == "__main__":
    main()
