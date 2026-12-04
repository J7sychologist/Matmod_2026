"""Минимальный пример пакета.

Запуск из корня репозитория:
    python -m templates.example
"""
from .example import mid_rect


def main():
    f = lambda x: x ** 2
    print("Интеграл x^2 от 0 до 1, средние прямоугольники")
    print("Точное значение: 1/3 = 0.333333")
    for n in (1, 2, 4, 8, 16):
        print(f"n = {n:2d}: I = {mid_rect(f, 0.0, 1.0, n):.6f}")


if __name__ == "__main__":
    main()
