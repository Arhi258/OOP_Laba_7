#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass

from tasks.task_2.exceptions.module import InvalidAircraftTypeError

AIRCRAFT_TYPES = (
    "Boeing 737",
    "Boeing 777",
    "Airbus A320",
    "Airbus A330",
)


def normalize_aircraft_type(aircraft_type: str) -> str:
    for allowed_type in AIRCRAFT_TYPES:
        if aircraft_type.strip().casefold() == allowed_type.casefold():
            return allowed_type

    raise InvalidAircraftTypeError(aircraft_type)


@dataclass
class Flight:
    destination: str
    number: str
    aircraft_type: str

    def __post_init__(self) -> None:
        self.destination = self.destination.strip()
        self.number = self.number.strip().upper()

        if not self.destination or not self.number:
            raise ValueError("Пункт назначения и номер не могут быть пустыми.")

        self.aircraft_type = normalize_aircraft_type(self.aircraft_type)

    def __str__(self) -> str:
        return (
            f"Пункт назначения: {self.destination}, "
            f"рейс: {self.number}, "
            f"самолет: {self.aircraft_type}"
        )
