#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.exceptions.module import TemperatureOutOfRangeError
from tasks.task_1.main import main
from tasks.task_1.temperature.module import check_temperature


@pytest.mark.parametrize("value", [-100, -50, 0, 50, 100])
def test_valid_temperature(value: float) -> None:
    check_temperature(value)


@pytest.mark.parametrize(
    "value",
    [-150, -100.1, 100.1, 150, float("inf")],
)
def test_invalid_temperature(value: float) -> None:
    with pytest.raises(TemperatureOutOfRangeError) as error:
        check_temperature(value)

    assert error.value.value == value


def test_exception_message() -> None:
    error = TemperatureOutOfRangeError(-150)

    assert str(error) == "-150 → значение вне допустимого диапазона."


def test_valid_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("builtins.input", lambda message: "25")

    main()

    assert "Температура в норме" in capsys.readouterr().out


def test_out_of_range_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("builtins.input", lambda message: "-150")

    main()

    assert "TemperatureOutOfRangeError: -150" in capsys.readouterr().out


def test_non_numeric_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("builtins.input", lambda message: "abc")

    main()

    assert "Ошибка: необходимо ввести число." in capsys.readouterr().out
