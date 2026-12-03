"""Lesson 04: lists, tuples, dictionaries, sets and comprehensions."""


def remove_duplicates(items: list[str]) -> list[str]:
    """Remove duplicates while preserving the original order."""
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def word_frequency(text: str) -> dict[str, int]:
    """Count words in text, ignoring case and basic surrounding punctuation."""
    counts: dict[str, int] = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(".,!?;:\"\'()[]{}")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def find_student(students: dict[str, float], name: str) -> float | None:
    """Find a student's score, returning None if the name is not present."""
    return students.get(name)


def common_items(first: list[str], second: list[str]) -> set[str]:
    """Return values that appear in both lists."""
    return set(first) & set(second)


def sort_people(people: list[dict[str, object]]) -> list[dict[str, object]]:
    """Sort people by age, then by name."""
    return sorted(people, key=lambda person: (person["age"], person["name"]))


def main() -> None:
    print(remove_duplicates(["red", "blue", "red", "green"]))
    print(word_frequency("Python is fun. Python is useful!"))
    scores = {"Mina": 91.0, "Noah": 84.0}
    print("Mina:", find_student(scores, "Mina"))
    print("Shared:", common_items(["python", "js"], ["js", "html"]))
    print(sort_people([{"name": "Noah", "age": 20}, {"name": "Mina", "age": 19}]))


if __name__ == "__main__":
    main()
