"""HW1 — реализуйте три метода прямоугольников.

Подсказка: как это устроено, показано в классном примере
homework/hw0/rectangles.py. Разрешённые библиотеки: numpy, matplotlib.
"""


def left_rect(f, a, b, n):
    """Левые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 0..n-1."""
    raise NotImplementedError("реализуйте левые прямоугольники")


def right_rect(f, a, b, n):
    """Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
    raise NotImplementedError("реализуйте правые прямоугольники")


def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(серёд разбиений)."""
    raise NotImplementedError("реализуйте средние прямоугольники")
