#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Общее задание 2.
# Напишите программу, которая будет генерировать матрицу
# из случайных целых чисел. Пользователь может указать
# число строк и столбцов, а также диапазон целых чисел.
# Произведите обработку ошибок ввода пользователя.

from tasks.task_0_2.matrix.module import generate_matrix


def main() -> None:
    try:
        rows = int(input("Введите количество строк: "))
        columns = int(input("Введите количество столбцов: "))
        minimum = int(input("Введите минимальное число: "))
        maximum = int(input("Введите максимальное число: "))

        matrix = generate_matrix(rows, columns, minimum, maximum)

    except ValueError as error:
        print("Ошибка ввода:", error)

    else:
        print("\nСгенерированная матрица:")

        for row in matrix:
            print(*row)


if __name__ == "__main__":
    main()
