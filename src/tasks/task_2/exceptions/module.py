#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class InvalidAircraftTypeError(Exception):
    def __init__(self, aircraft_type: str) -> None:
        self.aircraft_type = aircraft_type

        super().__init__(f"Недопустимый тип самолета: {aircraft_type}")
