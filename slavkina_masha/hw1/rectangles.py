"""HW1 — реализуйте три метода прямоугольников.

Подсказка: как это устроено, показано в классном примере
homework/hw0/rectangles.py. Разрешённые библиотеки: numpy, matplotlib.
"""


def left_rect(f, a, b, n):
    """Левые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 0..n-1."""
    h = (b-a)/n
    s_l = 0
    x_l = 0
    for i in range(n):
        x_l = a + i * h
        s_l += f(x_l)
    return s_l * h


def right_rect(f, a, b, n):
    """Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
    h = (b-a)/n
    x_r = 0
    s_r = 0
    for i in range(1, n+1):
        x_r = a + h * i
        s_r += f(x_r)
    return s_r * h


def mid_rect(f, a, b, n):
    """Средние прямоугольники: h * сумма f(серёд разбиений)."""
    h = (b-a)/n    
    x = 0
    s_m = 0
    for i in range(n):        
        x = a + h * (i+0.5)
        s_m += f(x)
    return s_m * h
