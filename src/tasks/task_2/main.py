#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Задание 2.
# Разработать консольное приложение для управления расписанием
# авиарейсов. Каждая запись должна включать пункт назначения,
# номер рейса и тип самолета.
# Программа должна обеспечивать сортировку по пунктам
# назначения, выборку рейсов по введенному типу самолета
# и добавление новых записей.
# Если таких рейсов нет — вывести сообщение об их отсутствии.
# Реализовать пользовательское исключение при вводе
# недопустимого типа самолета и использовать модуль logging
# для регистрации событий программы.

import logging

from tasks.task_2.exceptions.module import InvalidAircraftTypeError
from tasks.task_2.flight.module import AIRCRAFT_TYPES, Flight
from tasks.task_2.schedule.module import FlightSchedule

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(
        filename="flights.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )

    logger.info("Программа запущена")

    schedule = FlightSchedule()

    schedule.add_flight(Flight("Москва", "SU101", "Boeing 737"))
    schedule.add_flight(Flight("Казань", "SU202", "Airbus A320"))
    schedule.add_flight(Flight("Санкт-Петербург", "SU303", "Boeing 737"))

    try:
        while True:
            print("\nУправление расписанием авиарейсов")
            print("1. Добавить рейс")
            print("2. Вывести отсортированное расписание")
            print("3. Найти рейсы по типу самолета")
            print("0. Выход")

            choice = input("Выберите действие: ")

            try:
                if choice == "1":
                    destination = input("Введите пункт назначения: ")
                    number = input("Введите номер рейса: ")

                    print("Допустимые типы:", ", ".join(AIRCRAFT_TYPES))
                    aircraft_type = input("Введите тип самолета: ")

                    flight = Flight(destination, number, aircraft_type)
                    schedule.add_flight(flight)

                    print("Рейс успешно добавлен.")

                elif choice == "2":
                    print("\nРасписание авиарейсов:")

                    for flight in schedule.sort_by_destination():
                        print(flight)

                elif choice == "3":
                    print("Допустимые типы:", ", ".join(AIRCRAFT_TYPES))
                    aircraft_type = input("Введите тип самолета: ")

                    flights = schedule.find_by_aircraft(aircraft_type)

                    if flights:
                        for flight in flights:
                            print(flight)
                    else:
                        print("Рейсы данного типа отсутствуют.")

                elif choice == "0":
                    print("Завершение программы.")
                    break

                else:
                    print("Некорректный пункт меню.")
                    logger.warning("Некорректный пункт меню: %s", choice)

            except InvalidAircraftTypeError as error:
                print(f"{type(error).__name__}: {error}")
                logger.error("%s: %s", type(error).__name__, error)

            except ValueError as error:
                print("Ошибка:", error)
                logger.error("Ошибка ввода: %s", error)

    finally:
        logger.info("Программа завершена")


if __name__ == "__main__":
    main()
