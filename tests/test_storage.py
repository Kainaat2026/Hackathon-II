"""Unit tests for TodoStorage."""

from todo.storage import TodoStorage


def test_add_todo() -> None:
    """Adding a todo should return it with auto-incremented ID."""
    storage = TodoStorage()
    todo = storage.add("First task")
    assert todo.id == 1
    assert todo.description == "First task"
    assert todo.completed is False


def test_add_multiple_todos_increments_id() -> None:
    """IDs should auto-increment for each added todo."""
    storage = TodoStorage()
    todo1 = storage.add("First")
    todo2 = storage.add("Second")
    todo3 = storage.add("Third")
    assert todo1.id == 1
    assert todo2.id == 2
    assert todo3.id == 3


def test_get_existing_todo() -> None:
    """Get should return the todo if it exists."""
    storage = TodoStorage()
    added = storage.add("Task")
    retrieved = storage.get(added.id)
    assert retrieved == added


def test_get_nonexistent_todo() -> None:
    """Get should return None for nonexistent ID."""
    storage = TodoStorage()
    assert storage.get(999) is None


def test_get_all_empty() -> None:
    """Get all should return empty list when no todos."""
    storage = TodoStorage()
    assert storage.get_all() == []


def test_get_all_returns_sorted_by_id() -> None:
    """Get all should return todos sorted by ID."""
    storage = TodoStorage()
    storage.add("First")
    storage.add("Second")
    storage.add("Third")
    todos = storage.get_all()
    assert len(todos) == 3
    assert [t.id for t in todos] == [1, 2, 3]


def test_update_existing_todo() -> None:
    """Update should change description and return the todo."""
    storage = TodoStorage()
    storage.add("Original")
    updated = storage.update(1, "Modified")
    assert updated is not None
    assert updated.description == "Modified"
    assert storage.get(1).description == "Modified"


def test_update_nonexistent_todo() -> None:
    """Update should return None for nonexistent ID."""
    storage = TodoStorage()
    assert storage.update(999, "New") is None


def test_update_preserves_completed_status() -> None:
    """Update should not change completed status."""
    storage = TodoStorage()
    storage.add("Task")
    storage.toggle(1)
    storage.update(1, "Modified")
    assert storage.get(1).completed is True


def test_delete_existing_todo() -> None:
    """Delete should remove the todo and return True."""
    storage = TodoStorage()
    storage.add("Task")
    assert storage.delete(1) is True
    assert storage.get(1) is None


def test_delete_nonexistent_todo() -> None:
    """Delete should return False for nonexistent ID."""
    storage = TodoStorage()
    assert storage.delete(999) is False


def test_ids_not_reused_after_delete() -> None:
    """IDs should never be reused after deletion."""
    storage = TodoStorage()
    storage.add("First")
    storage.add("Second")
    storage.delete(1)
    third = storage.add("Third")
    assert third.id == 3


def test_toggle_incomplete_to_complete() -> None:
    """Toggle should mark incomplete todo as complete."""
    storage = TodoStorage()
    storage.add("Task")
    toggled = storage.toggle(1)
    assert toggled is not None
    assert toggled.completed is True


def test_toggle_complete_to_incomplete() -> None:
    """Toggle should mark complete todo as incomplete."""
    storage = TodoStorage()
    storage.add("Task")
    storage.toggle(1)
    toggled = storage.toggle(1)
    assert toggled is not None
    assert toggled.completed is False


def test_toggle_nonexistent_todo() -> None:
    """Toggle should return None for nonexistent ID."""
    storage = TodoStorage()
    assert storage.toggle(999) is None
