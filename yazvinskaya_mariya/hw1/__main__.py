"""HW1 — I = интеграл от 1 до 9 dx/x, n = 8.

Запуск из корня репозитория (для исходной заготовки):
    python -m homework.hw1
После копирования в свою папку:
    python -m ivanov_petr.hw1
"""
from .rectangles import left_rect, mid_rect, right_rect

# TODO: посчитайте ln(9) - ln(1) вручную и впишите число вместо None
EXACT = 2.19722457734


def main():
    if EXACT is None:
        print("Впишите вручную посчитанное значение ln(9) - ln(1)")
        print("в переменную EXACT в файле __main__.py")
        return

    f = lambda x: 1.0 / x
    a, b, n = 1.0, 9.0, 8

    print("HW1: I = интеграл от 1 до 9 dx/x, n = 8")
    print(f"Точное значение (вручную): {EXACT:.4f}")
    print()

    methods = [
        ("Левые прямоугольники   ", left_rect),
        ("Правые прямоугольники  ", right_rect),
        ("Средние прямоугольники ", mid_rect),
    ]
    for title, method in methods:
        try:
            value = method(f, a, b, n)
        except NotImplementedError as todo:
            print(f"{title}: ещё не готово — {todo}")
            continue
        abs_err = abs(value - EXACT)
        rel_err = abs_err / abs(EXACT)
        print(f"{title}: I = {value:.4f}, "
              f"абс. погрешность = {abs_err:.4f}, "
              f"отн. погрешность = {rel_err:.4f}")


if __name__ == "__main__":
    main()
