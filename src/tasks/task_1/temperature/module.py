#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from tasks.task_1.exceptions.module import TemperatureOutOfRangeError


def check_temperature(value: float) -> None:
    if not -100 <= value <= 100:
        raise TemperatureOutOfRangeError(value)
