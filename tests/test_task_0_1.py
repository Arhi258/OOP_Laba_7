#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_0_1.calculator.module import combine_values
from tasks.task_0_1.main import main


@pytest.mark.parametrize(
    "first, second, expected",
    [
        ("10", "20", 30),
        ("2.5", "3.5", 6.0),
        ("-10", "5", -5),
        ("10", "2.5", 12.5),
        ("Привет", "Мир", "ПриветМир"),
        ("10", "Python", "10Python"),
        ("Python", "10", "Python10"),
        ("", "Hello", "Hello"),
        ("", "", ""),
    ],
)
def test_combine_values(
    first: str,
    second: str,
    expected: int | float | str,
) -> None:
    assert combine_values(first, second) == expected


def test_main(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    values = iter(["10", "20"])
    monkeypatch.setattr("builtins.input", lambda message: next(values))

    main()

    assert "Результат: 30" in capsys.readouterr().out
