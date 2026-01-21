"""Data models for the todo application."""

from dataclasses import dataclass


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier.
        description: Non-empty string describing the task.
        completed: Whether the todo is complete. Defaults to False.
    """

    id: int
    description: str
    completed: bool = False
