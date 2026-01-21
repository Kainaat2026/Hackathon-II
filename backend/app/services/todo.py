"""Todo service for CRUD operations."""

import uuid
from datetime import datetime, timezone

from sqlmodel import Session, select

from app.models import Todo, User


class TodoService:
    """Service for todo operations with user scoping."""

    def __init__(self, session: Session, user: User) -> None:
        """Initialize with session and current user."""
        self.session = session
        self.user = user

    def list_todos(self) -> list[Todo]:
        """List all todos for the current user."""
        statement = (
            select(Todo)
            .where(Todo.user_id == self.user.id)
            .order_by(Todo.created_at.desc())
        )
        return list(self.session.exec(statement).all())

    def create_todo(self, description: str) -> Todo:
        """Create a new todo for the current user."""
        todo = Todo(user_id=self.user.id, description=description)
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def get_todo(self, todo_id: uuid.UUID) -> Todo | None:
        """Get a todo by ID if it belongs to the current user."""
        todo = self.session.get(Todo, todo_id)
        if todo and todo.user_id == self.user.id:
            return todo
        return None

    def update_todo(self, todo_id: uuid.UUID, description: str) -> Todo | None:
        """Update a todo's description."""
        todo = self.get_todo(todo_id)
        if not todo:
            return None

        todo.description = description
        todo.updated_at = datetime.now(timezone.utc)
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def delete_todo(self, todo_id: uuid.UUID) -> bool:
        """Delete a todo."""
        todo = self.get_todo(todo_id)
        if not todo:
            return False

        self.session.delete(todo)
        self.session.commit()
        return True

    def toggle_todo(self, todo_id: uuid.UUID) -> Todo | None:
        """Toggle a todo's completion status."""
        todo = self.get_todo(todo_id)
        if not todo:
            return None

        todo.completed = not todo.completed
        todo.updated_at = datetime.now(timezone.utc)
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo
