"""HW2 — Задача Коши тремя численными методами."""

from .rectangles import (
    euler,
    modified_euler,
    runge_kutta,
    runge,
    print_table
)


def main():
    a, b = 0.0, 1.0
    y0 = 2.0
    h = 0.1
    n0 = round((b - a) / h)
    eps = 1.0e-7

    methods = [
        ("Метод Эйлера", euler, 1),
        ("Модифицированный метод Эйлера", modified_euler, 2),
        ("Метод Рунге-Кутты 4-го порядка", runge_kutta, 4)
    ]

    print("HW2: y' + 3y = x, y(0) = 2")
    print(f"Отрезок: [{a}, {b}], h = {h}, eps = {eps}\n")

    for title, method, p in methods:
        print_table(title, method, a, b, y0, n0)

    print("Результаты по правилу Рунге:")
    print(f"{'Метод':<38} {'n':>8} {'y(1)':>15} {'delta':>15}")

    for title, method, p in methods:
        n, value, delta = runge(
            method, a, b, y0, n0, eps, p
        )

        print(
            f"{title:<38} {n:8d} "
            f"{value:15.8f} {delta:15.3e}"
        )


if __name__ == "__main__":
    main()
