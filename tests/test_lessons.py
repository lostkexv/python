"""Automated checks for the small, reusable lesson functions."""

import importlib

import pytest

fundamentals = importlib.import_module("lessons.python.01_fundamentals")
control_flow = importlib.import_module("lessons.python.02_control_flow")
functions = importlib.import_module("lessons.python.03_functions")
data_structures = importlib.import_module("lessons.python.04_data_structures")
oop = importlib.import_module("lessons.python.06_oop")
advanced = importlib.import_module("lessons.python.07_advanced_functions")
sqlite_lesson = importlib.import_module("lessons.python.10_sqlite_basics")


def test_rectangle_area() -> None:
    assert fundamentals.calculate_rectangle_area(4, 5) == 20


def test_rectangle_rejects_negative_dimensions() -> None:
    with pytest.raises(ValueError):
        fundamentals.calculate_rectangle_area(-1, 5)


def test_grade_boundaries() -> None:
    assert control_flow.calculate_grade(90) == "A"
    assert control_flow.calculate_grade(59) == "F"


def test_factorial() -> None:
    assert functions.factorial(5) == 120


def test_remove_duplicates_preserves_order() -> None:
    assert data_structures.remove_duplicates(["a", "b", "a"]) == ["a", "b"]


def test_word_frequency() -> None:
    assert data_structures.word_frequency("Hi hi!") == {"hi": 2}


def test_account_deposit_and_withdrawal() -> None:
    account = oop.SavingsAccount("Taylor", 500, minimum=100)
    account.deposit(50)
    account.withdraw(200)
    assert account.balance == 350


def test_account_prevents_below_minimum() -> None:
    account = oop.SavingsAccount("Taylor", 500, minimum=100)
    with pytest.raises(ValueError):
        account.withdraw(450)


def test_countdown_generator() -> None:
    assert list(advanced.countdown(3)) == [3, 2, 1]


def test_sqlite_crud(tmp_path) -> None:
    connection = sqlite_lesson.connect_database(tmp_path / "tasks.db")
    try:
        sqlite_lesson.create_tasks_table(connection)
        task_id = sqlite_lesson.add_task(connection, "Learn tests")
        assert sqlite_lesson.mark_task_complete(connection, task_id) is True
        assert sqlite_lesson.list_tasks(connection)[0]["completed"] == 1
    finally:
        connection.close()
