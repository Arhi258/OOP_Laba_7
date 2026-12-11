#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging

import pytest

from tasks.task_2.exceptions.module import InvalidAircraftTypeError
from tasks.task_2.flight.module import Flight
from tasks.task_2.schedule.module import FlightSchedule


def test_flight_creation() -> None:
    flight = Flight("Москва", "SU101", "Boeing 737")

    assert flight.destination == "Москва"
    assert flight.number == "SU101"
    assert flight.aircraft_type == "Boeing 737"


def test_normalization() -> None:
    flight = Flight(" Казань ", " su202 ", " airbus a320 ")

    assert flight.destination == "Казань"
    assert flight.number == "SU202"
    assert flight.aircraft_type == "Airbus A320"


@pytest.mark.parametrize("aircraft_type", ["ABC", ""])
def test_invalid_aircraft(aircraft_type: str) -> None:
    with pytest.raises(InvalidAircraftTypeError):
        Flight("Москва", "SU101", aircraft_type)


@pytest.mark.parametrize(
    "destination, number",
    [("", "SU101"), ("Москва", "")],
)
def test_empty_fields(destination: str, number: str) -> None:
    with pytest.raises(ValueError):
        Flight(destination, number, "Boeing 737")


def test_add_flight() -> None:
    schedule = FlightSchedule()
    flight = Flight("Москва", "SU101", "Boeing 737")

    schedule.add_flight(flight)

    assert schedule.flights == [flight]


def test_sort_by_destination() -> None:
    schedule = FlightSchedule(
        [
            Flight("Москва", "SU101", "Boeing 737"),
            Flight("Казань", "SU202", "Airbus A320"),
        ]
    )

    result = schedule.sort_by_destination()

    assert [flight.destination for flight in result] == [
        "Казань",
        "Москва",
    ]


def test_find_by_aircraft() -> None:
    schedule = FlightSchedule(
        [
            Flight("Москва", "SU101", "Boeing 737"),
            Flight("Казань", "SU202", "Airbus A320"),
            Flight("Санкт-Петербург", "SU303", "Boeing 737"),
        ]
    )

    result = schedule.find_by_aircraft("Boeing 737")

    assert [flight.number for flight in result] == ["SU101", "SU303"]


def test_no_matching_flights() -> None:
    schedule = FlightSchedule()

    assert schedule.find_by_aircraft("Airbus A330") == []


def test_invalid_search() -> None:
    schedule = FlightSchedule()

    with pytest.raises(InvalidAircraftTypeError):
        schedule.find_by_aircraft("ABC")


def test_add_logging(caplog: pytest.LogCaptureFixture) -> None:
    schedule = FlightSchedule()

    with caplog.at_level(logging.INFO):
        schedule.add_flight(Flight("Москва", "SU101", "Boeing 737"))

    assert "Добавлен рейс SU101" in caplog.text


def test_warning_logging(caplog: pytest.LogCaptureFixture) -> None:
    schedule = FlightSchedule()

    schedule.find_by_aircraft("Airbus A330")

    assert "Рейсы типа Airbus A330 отсутствуют" in caplog.text


def test_independent_schedules() -> None:
    first = FlightSchedule()
    second = FlightSchedule()

    first.add_flight(Flight("Москва", "SU101", "Boeing 737"))

    assert second.flights == []
