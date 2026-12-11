#!/usr/bin/env python3
# -*- coding: utf-8 -*-


def parse_number(value: str) -> int | float:
    try:
        return int(value)
    except ValueError:
        return float(value)


def combine_values(first: str, second: str) -> int | float | str:
    try:
        return parse_number(first) + parse_number(second)
    except ValueError:
        return first + second
