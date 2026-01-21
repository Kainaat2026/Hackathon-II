"""Unit tests for the Todo model."""

from todo.models import Todo


def test_todo_creation_with_defaults() -> None:
    """Todo should be created with completed=False by default."""
    todo = Todo(id=1, description="Test task")
    assert todo.id == 1
    assert todo.description == "Test task"
    assert todo.completed is False


def test_todo_creation_completed() -> None:
    """Todo can be created with completed=True."""
    todo = Todo(id=1, description="Done task", completed=True)
    assert todo.completed is True


def test_todo_equality() -> None:
    """Todos with same values should be equal (dataclass behavior)."""
    todo1 = Todo(id=1, description="Task")
    todo2 = Todo(id=1, description="Task")
    assert todo1 == todo2
