"""Шаблон решения ДЗ по математическому моделированию.

Замените docstring и реализацию под своё задание.
Запуск: python <фамилия_имя>/hwNN/__main__.py
"""
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description='HW01: логистическая модель')
    parser.add_argument('--r', type=float, default=0.1,
                        help='скорость роста, 1/год')
    parser.add_argument('--K', type=float, default=1000.0,
                        help='ёмкость среды, особей')
    parser.add_argument('--n0', type=float, default=10.0,
                        help='начальная популяция N(0), особей')
    parser.add_argument('--h', type=float, default=0.5,
                        help='шаг сетки')
    parser.add_argument('--t-max', type=float, default=100.0,
                        help='правая граница интервала, лет')
    return parser.parse_args()


def main():
    args = parse_args()
    # TODO: решите уравнение, постройте график, напечатайте таблицу ошибок
    print(f'r={args.r}, K={args.K}, N0={args.n0}, h={args.h}, t_max={args.t_max}')


if __name__ == '__main__':
    main()
