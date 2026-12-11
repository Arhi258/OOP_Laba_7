#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Задание 1.
# Пользователь вводит значение температуры. Если температура
# выходит за пределы -100 … +100 C, выбросите исключение
# TemperatureOutOfRangeError, содержащее введенное значение
# и сообщение.
# Пример вывода: TemperatureOutOfRangeError: -150 →
# значение вне допустимого диапазона.
# Если температура в норме — выведите: «Температура в норме».

from tasks.task_1.exceptions.module import TemperatureOutOfRangeError
from tasks.task_1.temperature.module import check_temperature


def main() -> None:
    try:
        value = float(input("Введите температуру: "))
        check_temperature(value)

    except TemperatureOutOfRangeError as error:
        print(f"{type(error).__name__}: {error}")

    except ValueError:
        print("Ошибка: необходимо ввести число.")

    else:
        print("Температура в норме")


if __name__ == "__main__":
    main()
