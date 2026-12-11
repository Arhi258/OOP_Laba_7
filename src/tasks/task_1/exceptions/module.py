#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class TemperatureOutOfRangeError(Exception):
    def __init__(self, value: float) -> None:
        self.value = value

        super().__init__(f"{value:g} → значение вне допустимого диапазона.")
