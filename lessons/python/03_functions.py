"""Lesson 03: parameters, return values, scope, *args and **kwargs."""

from collections.abc import Callable
from functools import reduce
from typing import TypeVar

T = TypeVar("T")


def add(*numbers: float) -> float:
    """Add any number of numeric arguments."""
    return sum(numbers)


def build_user(name: str, **details: object) -> dict[str, object]:
    """Create a user dictionary from a name and extra keyword details."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    return {"name": name.strip(), **details}


def apply_operation(left: float, right: float, operation: Callable[[float, float], float]) -> float:
    """Apply a supplied function to two values (a higher-order function)."""
    return operation(left, right)


def factorial(number: int) -> int:
    """Calculate factorial recursively; factorial is defined for non-negative integers."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if number in (0, 1):
        return 1
    return number * factorial(number - 1)


def make_multiplier(factor: float) -> Callable[[float], float]:
    """Return a closure that remembers the multiplier supplied to this function."""
    def multiply(value: float) -> float:
        return value * factor
    return multiply


def average(*numbers: float) -> float:
    """Return the arithmetic mean, requiring at least one number."""
    if not numbers:
        raise ValueError("Provide at least one number.")
    return reduce(lambda total, value: total + value, numbers) / len(numbers)


def main() -> None:
    print("Sum:", add(2, 4, 6, 8))
    print("User:", build_user("Sam", level="beginner", active=True))
    print("Operation:", apply_operation(4, 5, lambda a, b: a ** b))
    print("Factorial:", factorial(5))
    double = make_multiplier(2)
    print("Double 12:", double(12))
    print("Average:", average(10, 20, 30))


if __name__ == "__main__":
    main()
