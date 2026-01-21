"""In-memory storage for todo items."""

from todo.models import Todo


class TodoStorage:
    """In-memory storage for todos with CRUD operations.

    IDs are auto-incremented starting from 1 and never reused.
    """

    def __init__(self) -> None:
        """Initialize empty storage."""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Todo:
        """Add a new todo with the given description.

        Args:
            description: The todo description.

        Returns:
            The newly created Todo with assigned ID.
        """
        todo = Todo(id=self._next_id, description=description)
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get(self, id: int) -> Todo | None:
        """Get a todo by ID.

        Args:
            id: The todo ID to retrieve.

        Returns:
            The Todo if found, None otherwise.
        """
        return self._todos.get(id)

    def get_all(self) -> list[Todo]:
        """Get all todos ordered by ID.

        Returns:
            List of all todos sorted by ID.
        """
        return [self._todos[id] for id in sorted(self._todos.keys())]

    def update(self, id: int, description: str) -> Todo | None:
        """Update a todo's description.

        Args:
            id: The todo ID to update.
            description: The new description.

        Returns:
            The updated Todo if found, None otherwise.
        """
        todo = self._todos.get(id)
        if todo is None:
            return None
        todo.description = description
        return todo

    def delete(self, id: int) -> bool:
        """Delete a todo by ID.

        Args:
            id: The todo ID to delete.

        Returns:
            True if deleted, False if not found.
        """
        if id in self._todos:
            del self._todos[id]
            return True
        return False

    def toggle(self, id: int) -> Todo | None:
        """Toggle a todo's completion status.

        Args:
            id: The todo ID to toggle.

        Returns:
            The updated Todo if found, None otherwise.
        """
        todo = self._todos.get(id)
        if todo is None:
            return None
        todo.completed = not todo.completed
        return todo
