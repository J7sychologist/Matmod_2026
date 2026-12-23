"""HW2 — задача Коши y' + 3y = x, y(0) = 2 на отрезке [0, 1].

Запуск из корня репозитория (для исходной заготовки):
    python -m homework.hw2

После копирования в свою папку:
    python -m slavkina_masha.hw2

Этот файл изменять не нужно: он решает задачу каждым методом, печатает
таблицы значений и сводку по правилу Рунге. Что заполнять — input.py,
euler.py, modified_euler.py, runge_kutta.py, runge.py (см. README).
"""
from . import euler, modified_euler, runge_kutta
from .input import h, eps
from .runge import runge_split
from .output import print_table, print_runge

METHODS = [
    ("Метод Эйлера", euler.solve, euler.ORDER),
    ("Модифицированный метод Эйлера", modified_euler.solve,
     modified_euler.ORDER),
    ("Метод Рунге-Кутты 4-го порядка", runge_kutta.solve, runge_kutta.ORDER),
]


def run(name, solve_func, order):
    """Решить задачу методом, напечатать таблицу, вернуть строку сводки."""
    print(f"\n=== {name} ===")
    try:
        xs, ys = solve_func(h)
    except NotImplementedError:
        print("не реализовано")
        return None
    print_table(xs, ys)

    try:
        n_splits, h_min, delta = runge_split(solve_func, order)
    except NotImplementedError:
        print("правило Рунге не реализовано")
        return None
    return (name, n_splits, h_min, delta)


def main():
    print("HW2: задача Коши y' + 3y = x, y(0) = 2 на отрезке [0, 1]")
    rows = []
    for name, solve_func, order in METHODS:
        row = run(name, solve_func, order)
        if row is not None:
            rows.append(row)

    if rows:
        print(f"\n=== Правило Рунге: минимальное дробление шага "
              f"(eps = {eps}) ===")
        print_runge(rows)


if __name__ == "__main__":
    main()
