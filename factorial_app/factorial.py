"""Calculation of the factorial of a non-negative integer."""


def _validate(n):
    # bool is a subclass of int, but True/False are not meaningful arguments here
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"factorial() expects an integer, got {type(n).__name__}")
    if n < 0:
        raise ValueError("factorial() is not defined for negative numbers")


def factorial(n):
    """Return n! for a non-negative integer n (0! = 1)."""
    _validate(n)
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_sequence(n):
    """Return the list [0!, 1!, ..., n!]."""
    _validate(n)
    values = [1]
    for i in range(1, n + 1):
        values.append(values[-1] * i)
    return values
