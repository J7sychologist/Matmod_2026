"""Для красивого вывода."""


def print_table(x, y):
    """Печать таблицы значений x_n, y_n."""
    header = f"{'x':>6} | {'y':>12}"
    sep = "-" * len(header)

    print(header)
    print(sep)
    for xi, yi in zip(x, y):
        print(f"{xi:6.2f} | {yi:12.6f}")
    print(sep)


def print_runge(rows):
    """Печать сводки по правилу Рунге.

    rows — кортежи (метод, число дроблений, h_min, delta).
    """
    header = (f"{'Метод':<32} | {'дроблений':>9} | "
              f"{'h_min':>12} | {'delta':>10}")
    sep = "-" * len(header)

    print(header)
    print(sep)
    for name, n_splits, h_min, delta in rows:
        print(f"{name:<32} | {n_splits:>9} | {h_min:>12.3e} | "
              f"{delta:>10.3e}")
    print(sep)
