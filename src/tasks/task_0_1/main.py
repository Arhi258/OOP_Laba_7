#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Общее задание 1.
# Напишите программу, которая запрашивает ввод двух значений.
# Если хотя бы одно из них не является числом, то должна
# выполняться конкатенация, т.е. соединение строк.
# В остальных случаях введенные числа суммируются.

from tasks.task_0_1.calculator.module import combine_values


def main() -> None:
    first = input("Введите первое значение: ")
    second = input("Введите второе значение: ")

    print("Результат:", combine_values(first, second))


if __name__ == "__main__":
    main()
