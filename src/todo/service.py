"""Business logic and validation for todo operations."""

from dataclasses import dataclass

from todo.models import Todo
from todo.storage import TodoStorage


@dataclass
class Result:
    """Result of a service operation.

    Attributes:
        success: Whether the operation succeeded.
        message: Human-readable message describing the result.
        data: Optional data returned by the operation.
    """

    success: bool
    message: str
    data: Todo | list[Todo] | None = None


class TodoService:
    """Service layer for todo operations with validation."""

    def __init__(self, storage: TodoStorage | None = None) -> None:
        """Initialize service with optional storage.

        Args:
            storage: TodoStorage instance. Creates new one if not provided.
        """
        self._storage = storage if storage is not None else TodoStorage()

    def add_todo(self, description: str) -> Result:
        """Add a new todo.

        Args:
            description: The todo description.

        Returns:
            Result with success status and message.
        """
        if not description or not description.strip():
            return Result(
                success=False,
                message="Error: Description cannot be empty",
            )

        todo = self._storage.add(description.strip())
        return Result(
            success=True,
            message=f"Added todo #{todo.id}: {todo.description}",
            data=todo,
        )

    def list_todos(self) -> Result:
        """List all todos.

        Returns:
            Result with list of todos.
        """
        todos = self._storage.get_all()
        if not todos:
            return Result(
                success=True,
                message="No todos yet",
                data=[],
            )
        return Result(
            success=True,
            message="",
            data=todos,
        )

    def update_todo(self, id: int, description: str) -> Result:
        """Update a todo's description.

        Args:
            id: The todo ID to update.
            description: The new description.

        Returns:
            Result with success status and message.
        """
        if not description or not description.strip():
            return Result(
                success=False,
                message="Error: Description cannot be empty",
            )

        todo = self._storage.update(id, description.strip())
        if todo is None:
            return Result(
                success=False,
                message=f"Error: Todo #{id} not found",
            )

        return Result(
            success=True,
            message=f"Updated todo #{id}",
            data=todo,
        )

    def delete_todo(self, id: int) -> Result:
        """Delete a todo.

        Args:
            id: The todo ID to delete.

        Returns:
            Result with success status and message.
        """
        if self._storage.delete(id):
            return Result(
                success=True,
                message=f"Deleted todo #{id}",
            )
        return Result(
            success=False,
            message=f"Error: Todo #{id} not found",
        )

    def toggle_todo(self, id: int) -> Result:
        """Toggle a todo's completion status.

        Args:
            id: The todo ID to toggle.

        Returns:
            Result with success status and message.
        """
        todo = self._storage.toggle(id)
        if todo is None:
            return Result(
                success=False,
                message=f"Error: Todo #{id} not found",
            )

        status = "complete" if todo.completed else "incomplete"
        return Result(
            success=True,
            message=f"Todo #{id} is now {status}",
            data=todo,
        )
