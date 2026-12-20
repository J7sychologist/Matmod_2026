"""Правило Рунге: минимальное дробление шага."""
from .input import h as h_start, eps


def runge_delta(y_h, y_h2, order):
    return abs(y_h2 - y_h) / (2 ** order - 1)


def runge_split(solve, order):
    h_cur = h_start
    n_splits = 0

    while True:
        xs1, ys1 = solve(h_cur)
        xs2, ys2 = solve(h_cur / 2.0)
        y_coarse = ys1[-1]
        y_fine = ys2[-1]

        delta = runge_delta(y_coarse, y_fine, order)
        if delta < eps:
            break
        h_cur = h_cur / 2.0
        n_splits += 1
    return n_splits, h_cur, delta


"""
Больше всего дроблений понадобилось методу Эйлера, а меньше всего - методу Рунге-Кутты.
Это из-за точностьи методов: у метода Эйлера 1 порядок точности,
у модифицированного метода Эйлера второй порядок точности, а у РК4,
логично, 4 порядок точности. Поэтому более точным методам надо меньше дроблений шагов, 
для достижения той же точности
"""