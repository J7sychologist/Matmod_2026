"""СW1 - Приближённые методы решения дифференциальных уравнений."""
from .euler import solve as euler_solve
from .modified_euler import solve as modified_euler_solve
from .runge_kutta import solve as rk4_solve
from .output import print_table


def run(name, solve_func):
    print(f"\n=== {name} ===")
    try:
        x, y, y_ex, err = solve_func()
        print_table(x, y, y_ex, err)
    except NotImplementedError:
        print("не реализовано")


if __name__ == "__main__":
    run("Метод Эйлера", euler_solve)
    run("Модифицированный метод Эйлера", modified_euler_solve)
    run("Рунге-Кутта 4-го порядка", rk4_solve)