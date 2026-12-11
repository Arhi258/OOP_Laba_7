#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
from dataclasses import dataclass, field

from tasks.task_2.flight.module import Flight, normalize_aircraft_type

logger = logging.getLogger(__name__)


@dataclass
class FlightSchedule:
    flights: list[Flight] = field(default_factory=list)

    def add_flight(self, flight: Flight) -> None:
        self.flights.append(flight)

        logger.info("Добавлен рейс %s", flight.number)

    def sort_by_destination(self) -> list[Flight]:
        logger.info("Выполнена сортировка рейсов")

        return sorted(
            self.flights,
            key=lambda flight: flight.destination.casefold(),
        )

    def find_by_aircraft(self, aircraft_type: str) -> list[Flight]:
        aircraft_type = normalize_aircraft_type(aircraft_type)

        result = [
            flight
            for flight in self.sort_by_destination()
            if flight.aircraft_type == aircraft_type
        ]

        if result:
            logger.info(
                "Найдено рейсов типа %s: %s",
                aircraft_type,
                len(result),
            )
        else:
            logger.warning("Рейсы типа %s отсутствуют", aircraft_type)

        return result
