from .rectangles import left_rect, mid_rect, right_rect

EXACT = 2.1972


def main():
    f = lambda x: 1.0 / x
    a, b, n = 1.0, 9.0, 8

    print("HW1: I = интеграл от 1 до 9 dx/x, n = 8")
    print(f"Точное значение (вручную): {EXACT:.4f}")
    print()

    ms = [
        ("Левые прямоугольники   ", left_rect),
        ("Правые прямоугольники  ", right_rect),
        ("Средние прямоугольники ", mid_rect),
    ]
    for name, fn in ms:
        v = fn(f, a, b, n)
        d = abs(v - EXACT)
        print(f"{name}: I = {v:.4f}, "
              f"абс. погрешность = {d:.4f}, "
              f"отн. погрешность = {d / abs(EXACT):.4f}")


if __name__ == "__main__":
    main()
