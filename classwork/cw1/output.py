"""Для красивого вывода."""


def print_table(x, y, y_ex, err):
    """Печать таблицы результатов."""
    header = f"{'x':>6} | {'y (числ.)':>10} | {'y (точное)':>10} | {'|ошибка|':>10}"
    sep = "-" * len(header)

    print(header)
    print(sep)
    for xi, yi, ye, ei in zip(x, y, y_ex, err):
        print(f"{xi:6.2f} | {yi:10.6f} | {ye:10.6f} | {ei:10.2e}")
    print(sep)