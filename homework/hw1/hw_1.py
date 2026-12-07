import numpy as np


def left_rect(f, a, b, n):
    x = np.linspace(a, b, n + 1)[:-1]
    return (b - a) / n * f(x).sum()


def right_rect(f, a, b, n):
    x = np.linspace(a, b, n + 1)[1:]
    return (b - a) / n * f(x).sum()


def mid_rect(f, a, b, n):
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    return (b - a) / n * f(x).sum()


def runge(method, f, a, b, n0, eps, p):
    theta = 1.0 / (2.0 ** p - 1.0)
    n = n0
    i_n = method(f, a, b, n)

    while True:
        i_2n = method(f, a, b, 2 * n)
        delta = theta * abs(i_2n - i_n)

        if delta <= eps:
            return 2 * n, i_2n, delta

        n *= 2
        i_n = i_2n


f = lambda x: 1.0 / x
a, b = 1.0, 9.0
n0, eps = 8, 1e-3

exact = np.log(b) - np.log(a)

print("Интеграл от 1 до 9 dx/x")
print(f"Точное значение: {exact:.4f}")
print()

methods = [
    ("Левые прямоугольники   (p=1)", left_rect, 1),
    ("Правые прямоугольники  (p=1)", right_rect, 1),
    ("Средние прямоугольники (p=2)", mid_rect, 2)
]

for title, method, p in methods:
    n, value, delta = runge(method, f, a, b, n0, eps, p)
    error = abs(value - exact)

    print(f"{title}:")
    print(f"Число разбиений: {n}")
    print(f"Приближённое значение: {value:.4f}")
    print(f"Оценка Рунге: {delta:.6f}")
    print(f"Абсолютная погрешность: {error:.4f}")
    print()

