"""Входные данные задачи Коши."""
import numpy as np

# Заполните:
a = None    # левая граница отрезка
b = None    # правая граница отрезка
h = None    # шаг сетки
y0 = None   # начальное условие y(a)


def f(x, y):
    """Правая часть дифференциального уравнения y' = f(x, y)."""
    raise NotImplementedError


def ex_sol(x):
    """Точное решение задачи — для оценки погрешности."""
    raise NotImplementedError


def solve_ivp(step):
    """Универсальный решатель: проходит по сетке, применяя шаг step(x, y, h)."""
    raise NotImplementedError