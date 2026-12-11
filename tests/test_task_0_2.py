#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_0_2.main import main
from tasks.task_0_2.matrix.module import generate_matrix


def test_matrix_dimensions() -> None:
    matrix = generate_matrix(3, 4, 1, 10)

    assert len(matrix) == 3
    assert all(len(row) == 4 for row in matrix)


def test_matrix_values() -> None:
    matrix = generate_matrix(5, 5, -10, 10)

    assert all(-10 <= value <= 10 for row in matrix for value in row)


def test_equal_limits() -> None:
    assert generate_matrix(2, 3, 7, 7) == [[7, 7, 7], [7, 7, 7]]


def test_single_element() -> None:
    assert generate_matrix(1, 1, 5, 5) == [[5]]


@pytest.mark.parametrize(
    "rows, columns",
    [(0, 3), (3, 0), (-1, 3), (3, -1)],
)
def test_invalid_dimensions(rows: int, columns: int) -> None:
    with pytest.raises(ValueError):
        generate_matrix(rows, columns, 1, 10)


def test_invalid_range() -> None:
    with pytest.raises(ValueError):
        generate_matrix(3, 3, 10, 1)


def test_invalid_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("builtins.input", lambda message: "abc")

    main()

    assert "Ошибка ввода" in capsys.readouterr().out


def test_valid_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    values = iter(["2", "2", "5", "5"])
    monkeypatch.setattr("builtins.input", lambda message: next(values))

    main()

    assert "5 5\n5 5" in capsys.readouterr().out
