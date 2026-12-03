"""Lesson 10: SQLite CRUD using only Python's standard library."""

import sqlite3
from pathlib import Path


def connect_database(path: Path) -> sqlite3.Connection:
    """Open a SQLite database and return its connection."""
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def create_tasks_table(connection: sqlite3.Connection) -> None:
    """Create the tasks table if it does not already exist."""
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
    """)
    connection.commit()


def add_task(connection: sqlite3.Connection, title: str) -> int:
    """Insert a task safely and return its generated ID."""
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Task title cannot be empty.")
    cursor = connection.execute("INSERT INTO tasks (title) VALUES (?)", (cleaned,))
    connection.commit()
    return int(cursor.lastrowid)


def list_tasks(connection: sqlite3.Connection) -> list[dict[str, object]]:
    """Return all tasks as ordinary dictionaries."""
    rows = connection.execute("SELECT id, title, completed FROM tasks ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def mark_task_complete(connection: sqlite3.Connection, task_id: int) -> bool:
    """Mark one task complete; return whether a row was updated."""
    cursor = connection.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    connection.commit()
    return cursor.rowcount > 0


def main() -> None:
    database_path = Path("data/tasks.db")
    with connect_database(database_path) as connection:
        create_tasks_table(connection)
        task_id = add_task(connection, "Read the SQLite lesson")
        mark_task_complete(connection, task_id)
        print(list_tasks(connection))


if __name__ == "__main__":
    main()
