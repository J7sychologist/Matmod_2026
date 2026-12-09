"""HW1 — реализуйте три метода прямоугольников.

Подсказка: как это устроено, показано в классном примере
homework/hw0/rectangles.py. Разрешённые библиотеки: numpy, matplotlib.
"""
def left_rect(f, a, b, n):
    """Метод левых прямоугольников."""
    h = (b - a) / n
    result = 0

    for i in range(n):
        x = a + i * h
        result += f(x)

    return h * result


def right_rect(f, a, b, n):
    """Метод правых прямоугольников."""
    h = (b - a) / n
    result = 0

    for i in range(1, n + 1):
        x = a + i * h
        result += f(x)

    return h * result


def mid_rect(f, a, b, n):
    """Метод средних прямоугольников."""
    h = (b - a) / n
    result = 0

    for i in range(n):
        x = a + (i + 0.5) * h
        result += f(x)

    return h * result
