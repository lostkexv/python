"""Lesson 02: conditions, truth values, loops and small algorithms."""


def classify_number(number: int) -> str:
    """Classify an integer as positive, negative or zero, and even or odd."""
    if number == 0:
        return "zero"
    sign = "positive" if number > 0 else "negative"
    parity = "even" if number % 2 == 0 else "odd"
    return f"{sign} {parity} number"


def calculate_grade(score: float) -> str:
    """Convert a score from 0 to 100 into a simple letter grade."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def multiplication_table(number: int, limit: int = 10) -> list[str]:
    """Return formatted multiplication-table rows."""
    if limit < 1:
        raise ValueError("Limit must be at least 1.")
    return [f"{number} x {step} = {number * step}" for step in range(1, limit + 1)]


def sum_even_numbers(numbers: list[int]) -> int:
    """Sum only the even numbers in a list."""
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total


def count_vowels(text: str) -> int:
    """Count English vowel characters without caring about letter case."""
    vowels = set("aeiou")
    return sum(1 for character in text.lower() if character in vowels)


def main() -> None:
    print(classify_number(-7))
    print("Grade:", calculate_grade(86))
    print("Even total:", sum_even_numbers([1, 2, 3, 4, 5, 6]))
    print("Vowels:", count_vowels("Learning Python"))
    print("\n".join(multiplication_table(7)))


if __name__ == "__main__":
    main()
