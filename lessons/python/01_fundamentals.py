"""Lesson 01: variables, types, conversions and basic expressions."""


def describe_value(value: object) -> str:
    """Return a readable description of a value and its Python type."""
    return f"{value!r} is an instance of {type(value).__name__}"


def convert_to_number(raw_value: str) -> int | float:
    """Convert text to an integer or float, rejecting invalid input clearly."""
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("A number cannot be empty.")
    try:
        return int(cleaned)
    except ValueError:
        try:
            return float(cleaned)
        except ValueError as error:
            raise ValueError(f"{raw_value!r} is not a valid number.") from error


def calculate_rectangle_area(width: float, height: float) -> float:
    """Calculate a rectangle's area after validating its dimensions."""
    if width < 0 or height < 0:
        raise ValueError("Width and height cannot be negative.")
    return width * height


def format_profile(name: str, age: int, learning_python: bool = True) -> str:
    """Create a formatted profile using an f-string."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    if age < 0:
        raise ValueError("Age cannot be negative.")
    status = "learning Python" if learning_python else "not currently learning Python"
    return f"{name.strip()} is {age} years old and is {status}."


def main() -> None:
    """Run a few demonstrations for this lesson."""
    score = 92
    temperature = 26.5
    learner_name = "Alex"
    is_learning = True
    nothing_yet = None

    for value in (score, temperature, learner_name, is_learning, nothing_yet):
        print(describe_value(value))

    print("Area:", calculate_rectangle_area(8, 4))
    print(format_profile("Alex", 18))
    print("Converted number:", convert_to_number("42.5"))


if __name__ == "__main__":
    main()
