"""Правило Рунге: минимальное дробление шага."""
from .input import h as h_start, eps


def runge_delta(y_h, y_h2, order):
    return abs(y_h2 - y_h) / (2 ** order - 1)


def runge_split(solve, order):
    h_cur = h_start
    n_splits = 0
    while True:
        _, ys_h = solve(h_cur)
        _, ys_h2 = solve(h_cur / 2)
        delta = runge_delta(ys_h[-1], ys_h2[-1], order)
        if delta < eps:
            return n_splits, h_cur / 2, delta
        h_cur /= 2
        n_splits += 1


"""
Больше всего дроблений понадобилось методу Эйлера, а меньше всего - методу Рунге-Кутты.
Это из-за точностьи методов: у метода Эйлера 1 порядок точности,
у модифицированного метода Эйлера второй порядок точности, а у РК4,
логично, 4 порядок точности. Поэтому более точным методам надо меньше дроблений шагов, 
для достижения той же точности
"""