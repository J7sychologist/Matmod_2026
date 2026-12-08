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
	return round(s_l * h, 4)	
	
def right_rect(f, a, b, n):
	"""Правые прямоугольники: h * сумма f(x_i), x_i = a + i*h, i = 1..n."""
	h = (b-a)/n
	x_r = 0
	s_r = 0
	for i in range(n):
		x_r = a + h * (i+1)
		s_r += f(x_r)
	return round(s_r * h, 4)

def mid_rect(f, a, b, n):
	"""Средние прямоугольники: h * сумма f(серёд разбиений)."""
	h = (b-a)/n
	x_l = 0
	x_r = 0
	s_m = 0
	for i in range(n):
		x_l = a + i * h
		x_r = a + h * (i+1)
		s_m += f((x_l + x_r)/2)
	return round(s_m * h, 4)
