import math

import pytest

from factorial_app import factorial, factorial_sequence


@pytest.mark.parametrize(
    "n, expected",
    [(0, 1), (1, 1), (2, 2), (3, 6), (5, 120), (10, 3628800), (12, 479001600)],
)
def test_known_values(n, expected):
    assert factorial(n) == expected


def test_large_number_matches_math_module():
    assert factorial(100) == math.factorial(100)


@pytest.mark.parametrize("n", range(0, 30))
def test_recurrence_n_times_previous(n):
    if n > 0:
        assert factorial(n) == n * factorial(n - 1)


def test_negative_number_raises_value_error():
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("bad", [2.5, "5", None, True, [3]])
def test_non_integer_raises_type_error(bad):
    with pytest.raises(TypeError):
        factorial(bad)


def test_sequence():
    assert factorial_sequence(5) == [1, 1, 2, 6, 24, 120]


def test_sequence_of_zero():
    assert factorial_sequence(0) == [1]


def test_sequence_negative_raises():
    with pytest.raises(ValueError):
        factorial_sequence(-3)
