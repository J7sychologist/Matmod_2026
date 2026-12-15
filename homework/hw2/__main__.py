"""HW2 — задача Коши y' + 3y = x, y(0) = 2 на отрезке [0, 1], h = 0.1.

Запуск из корня репозитория (для исходной заготовки):
    python -m homework.hw2

После копирования в свою папку:
    python -m ivanov_petr.hw2
"""

from .ode_methods import euler_step, modified_euler_step, rk4_step


def f(x, y):
    """Правая часть уравнения: y' = f(x, y) = x - 3y."""
    return x - 3.0 * y


X0, Y0 = 0.0, 2.0    # начальное условие y(0) = 2
B = 1.0              # правая граница отрезка
H = 0.1              # шаг сетки


def solve(step):
    """Пройти по сетке от X0 до B с шагом H, применяя step(f, x, y, h).

    Возвращает списки узлов сетки и значений решения.
    """
    n = round((B - X0) / H)
    xs, ys = [X0], [Y0]
    x, y = X0, Y0
    for _ in range(n):
        y = step(f, x, y, H)
        x = round(x + H, 10)
        xs.append(x)
        ys.append(y)
    return xs, ys


METHODS = [
    ("Метод Эйлера", euler_step),
    ("Модифицированный метод Эйлера", modified_euler_step),
    ("Метод Рунге-Кутты 4-го порядка", rk4_step),
]


def main():
    print("HW2: y' + 3y = x, y(0) = 2 на отрезке [0, 1], h = 0.1")
    print()
    y1 = {}
    for title, step in METHODS:
        print(f"=== {title} ===")
        try:
            xs, ys = solve(step)
        except NotImplementedError as todo:
            print(f"ещё не готово — {todo}")
            print()
            continue
        print(f"{'x':>6} | {'y':>12}")
        print("-" * 21)
        for x, y in zip(xs, ys):
            print(f"{x:6.1f} | {y:12.6f}")
        print()
        y1[title] = ys[-1]

    if len(y1) == len(METHODS):
        print("=== Сравнение методов в точке x = 1 ===")
        rk4_title = METHODS[-1][0]
        rk4_y1 = y1[rk4_title]
        for title, _ in METHODS:
            print(f"y(1) ({title}): {y1[title]:.4f}, "
                  f"отличие от РК4: {abs(y1[title] - rk4_y1):.4f}")


if __name__ == "__main__":
    main()
