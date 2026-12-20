"""Правило Рунге: минимальное дробление шага."""
from .input import h as h_start, eps


def runge_delta(y_h, y_h2, order):
    return abs(y_h2 - y_h) / (2 ** order - 1)


def runge_split(solve, order):
    h0 = h_start
    n = 0
    _, ys_h = solve(h0)
    y_h = ys_h[-1]
    while True:
        _, ys_h2 = solve(h0 / 2)
        y_h2 = ys_h2[-1]
        delta = runge_delta(y_h, y_h2, order)
        if delta < eps:
            return n, h0, delta
        n += 1
        h0 /= 2
        y_h = y_h2

# Вывод по работе (пункт 6 условия): оформите текстом в тройных кавычках
# прямо здесь, например:
# """
# Эйлеру понадобилось 19 дроблений шага, модифицированному Эйлеру — 18,
# а РК4 — всего 16, потому что эти методы имеют 1, 2 и 4 порядки точности соответственно.
# """
