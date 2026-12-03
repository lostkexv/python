"""Lesson 07: decorators, iterators, generators and context managers."""

from collections.abc import Callable, Iterator
from functools import wraps
from time import perf_counter
from typing import Any, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def log_call(function: F) -> F:
    """Print a short message before calling a function, preserving its metadata."""
    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Calling {function.__name__}")
        return function(*args, **kwargs)
    return wrapper  # type: ignore[return-value]


def measure_time(function: F) -> F:
    """Measure and display how long a function call takes."""
    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            print(f"{function.__name__} took {elapsed:.6f}s")
    return wrapper  # type: ignore[return-value]


def countdown(start: int) -> Iterator[int]:
    """Yield numbers from start down to one without building a list."""
    if start < 0:
        raise ValueError("Start must not be negative.")
    while start > 0:
        yield start
        start -= 1


def read_chunks(items: list[str], chunk_size: int) -> Iterator[list[str]]:
    """Yield a list in smaller chunks."""
    if chunk_size < 1:
        raise ValueError("Chunk size must be at least one.")
    for index in range(0, len(items), chunk_size):
        yield items[index:index + chunk_size]


class ManagedMessage:
    """A tiny context manager demonstrating __enter__ and __exit__."""

    def __init__(self, message: str) -> None:
        self.message = message

    def __enter__(self) -> str:
        print("Entering context")
        return self.message

    def __exit__(self, exception_type: object, exception: object, traceback: object) -> bool:
        print("Leaving context")
        return False  # Do not suppress exceptions.


@log_call
def greet(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    print(greet("Python learner"))
    print(list(countdown(5)))
    print(list(read_chunks(["a", "b", "c", "d", "e"], 2)))
    with ManagedMessage("Context managers control setup and cleanup.") as message:
        print(message)


if __name__ == "__main__":
    main()
