"""Unit tests for TodoService."""

from todo.service import TodoService


def test_add_todo_success() -> None:
    """Adding a valid todo should succeed."""
    service = TodoService()
    result = service.add_todo("Buy groceries")
    assert result.success is True
    assert "Added todo #1" in result.message
    assert result.data is not None
    assert result.data.description == "Buy groceries"


def test_add_todo_empty_description() -> None:
    """Adding empty description should fail."""
    service = TodoService()
    result = service.add_todo("")
    assert result.success is False
    assert "cannot be empty" in result.message


def test_add_todo_whitespace_only() -> None:
    """Adding whitespace-only description should fail."""
    service = TodoService()
    result = service.add_todo("   ")
    assert result.success is False
    assert "cannot be empty" in result.message


def test_add_todo_strips_whitespace() -> None:
    """Description should be stripped of leading/trailing whitespace."""
    service = TodoService()
    result = service.add_todo("  Task with spaces  ")
    assert result.data.description == "Task with spaces"


def test_list_todos_empty() -> None:
    """Listing empty todos should show friendly message."""
    service = TodoService()
    result = service.list_todos()
    assert result.success is True
    assert result.message == "No todos yet"
    assert result.data == []


def test_list_todos_with_items() -> None:
    """Listing should return all todos."""
    service = TodoService()
    service.add_todo("First")
    service.add_todo("Second")
    result = service.list_todos()
    assert result.success is True
    assert len(result.data) == 2


def test_update_todo_success() -> None:
    """Updating existing todo should succeed."""
    service = TodoService()
    service.add_todo("Original")
    result = service.update_todo(1, "Modified")
    assert result.success is True
    assert "Updated todo #1" in result.message


def test_update_todo_not_found() -> None:
    """Updating nonexistent todo should fail."""
    service = TodoService()
    result = service.update_todo(999, "New")
    assert result.success is False
    assert "not found" in result.message


def test_update_todo_empty_description() -> None:
    """Updating with empty description should fail."""
    service = TodoService()
    service.add_todo("Original")
    result = service.update_todo(1, "")
    assert result.success is False
    assert "cannot be empty" in result.message


def test_delete_todo_success() -> None:
    """Deleting existing todo should succeed."""
    service = TodoService()
    service.add_todo("Task")
    result = service.delete_todo(1)
    assert result.success is True
    assert "Deleted todo #1" in result.message


def test_delete_todo_not_found() -> None:
    """Deleting nonexistent todo should fail."""
    service = TodoService()
    result = service.delete_todo(999)
    assert result.success is False
    assert "not found" in result.message


def test_toggle_todo_to_complete() -> None:
    """Toggling incomplete todo should mark it complete."""
    service = TodoService()
    service.add_todo("Task")
    result = service.toggle_todo(1)
    assert result.success is True
    assert "now complete" in result.message


def test_toggle_todo_to_incomplete() -> None:
    """Toggling complete todo should mark it incomplete."""
    service = TodoService()
    service.add_todo("Task")
    service.toggle_todo(1)
    result = service.toggle_todo(1)
    assert result.success is True
    assert "now incomplete" in result.message


def test_toggle_todo_not_found() -> None:
    """Toggling nonexistent todo should fail."""
    service = TodoService()
    result = service.toggle_todo(999)
    assert result.success is False
    assert "not found" in result.message
