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
