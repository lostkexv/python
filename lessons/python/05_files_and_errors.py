"""Lesson 05: exceptions, pathlib, JSON and safe file operations."""

import json
from pathlib import Path
from typing import Any


def safe_divide(numerator: float, denominator: float) -> float:
    """Divide two numbers and raise a helpful error for a zero denominator."""
    if denominator == 0:
        raise ZeroDivisionError("The denominator must not be zero.")
    return numerator / denominator


def load_json(path: Path) -> Any:
    """Load JSON data from a UTF-8 file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path: Path, data: object) -> None:
    """Save JSON data, creating parent directories when needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def read_text(path: Path) -> str:
    """Read a text file using UTF-8 encoding."""
    return path.read_text(encoding="utf-8")


def count_lines(path: Path) -> int:
    """Count the lines in a text file."""
    with path.open("r", encoding="utf-8") as file:
        return sum(1 for _ in file)


def main() -> None:
    demo_path = Path("data/demo.json")
    sample_data = {"topic": "file handling", "completed": False, "attempts": 3}
    save_json(demo_path, sample_data)
    print("Saved:", demo_path)
    print("Loaded:", load_json(demo_path))
    print("12 / 3 =", safe_divide(12, 3))


if __name__ == "__main__":
    main()
