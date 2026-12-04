"""Порядок запуска и вывода результатов.

Запуск из корня репозитория (после того как скопировали шаблон в свою папку):

    python -m ivanov_petr.hw1
"""

import numpy as np

from . import methods


def main():
    # 1. Исходные данные задания
    values = np.array([1.0, 2.0, 3.0])

    # 2. Расчёты — вызываем функции из methods.py
    result = methods.mean_value(values)

    # 3. Вывод результатов
    print("Среднее:", result)


if __name__ == "__main__":
    main()
