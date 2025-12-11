from math import hypot


def cg_distance(
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    x3: int,
    y3: int,
    x4: int,
    y4: int,
) -> float:
    """
    Возвращает расстояние между центрами тяжести двух прямоугольников.

    Прямоугольники заданы координатами:
    (x1, y1) – левый верхний угол первого,
    (x2, y2) – правый нижний угол первого,
    (x3, y3) – левый верхний угол второго,
    (x4, y4) – правый нижний угол второго.
    """
    center1_x = (x1 + x2) / 2
    center1_y = (y1 + y2) / 2
    center2_x = (x3 + x4) / 2
    center2_y = (y3 + y4) / 2

    return hypot(center1_x - center2_x, center1_y - center2_y)


def corner_distance(
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    x3: int,
    y3: int,
    x4: int,
    y4: int,
) -> float:
    """
    Возвращает сумму расстояний между:
    - верхними левыми углами прямоугольников;
    - нижними правыми углами прямоугольников.
    """
    top_left = hypot(x1 - x3, y1 - y3)
    bottom_right = hypot(x2 - x4, y2 - y4)
    return top_left + bottom_right

def read_int(prompt: str) -> int:
    """Считывает одно целое число с обработкой ошибок ввода."""
    while True:
        raw_value = input(prompt)
        try:
            return int(raw_value)
        except ValueError:
            print("Ошибка: нужно ввести целое число. Попробуйте ещё раз.")


def read_rectangle(rect_number: int) -> tuple[int, int, int, int]:
    """
    Считывает координаты одного прямоугольника.

    Возвращает кортеж (x_left, y_top, x_right, y_bottom).
    """
    print(f"\nПрямоугольник {rect_number}:")
    x_left = read_int("  x левого верхнего угла: ")
    y_top = read_int("  y левого верхнего угла: ")
    x_right = read_int("  x правого нижнего угла: ")
    y_bottom = read_int("  y правого нижнего угла: ")
    return x_left, y_top, x_right, y_bottom


def main() -> None:
    """Точка входа в программу: диалоговый интерфейс."""
    print("Программа для вычисления расстояния между прямоугольниками.")

    while True:
        print("\nМеню:")
        print(" 1 — расстояние между центрами тяжести")
        print(" 2 — сумма расстояний между углами")
        print(" 0 — выход")

        menu_choice = input("Выберите пункт меню: ").strip()

        if menu_choice == "0":
            print("Работа программы завершена.")
            break

        if menu_choice not in {"1", "2"}:
            print("Неизвестная команда. Повторите ввод.")
            continue

        rect1 = read_rectangle(1)
        rect2 = read_rectangle(2)

        x1, y1, x2, y2 = rect1
        x3, y3, x4, y4 = rect2

        if menu_choice == "1":
            distance = cg_distance(
                x1,
                y1,
                x2,
                y2,
                x3,
                y3,
                x4,
                y4,
            )
            print(
                f"\nРасстояние между центрами тяжести: "
                f"{distance:.2f}"
            )
        else:
            distance = corner_distance(
                x1,
                y1,
                x2,
                y2,
                x3,
                y3,
                x4,
                y4,
            )
            print(
                "\nСумма расстояний "
                f"углами: {distance:.2f}"
            )
