"""MCP tools for todo operations."""

import uuid
from typing import Any

from sqlmodel import Session

from app.models import User
from app.services.todo import TodoService


class TodoTools:
    """Tool functions for AI agent to manage todos."""

    def __init__(self, session: Session, user: User) -> None:
        """Initialize with session and user."""
        self.service = TodoService(session, user)

    def list_todos(self) -> str:
        """List all todos for the user."""
        todos = self.service.list_todos()
        if not todos:
            return "You have no todos."

        lines = [f"You have {len(todos)} todo(s):"]
        for i, todo in enumerate(todos, 1):
            status = "[x]" if todo.completed else "[ ]"
            lines.append(f"  {i}. {status} {todo.description} (id: {todo.id})")

        completed = sum(1 for t in todos if t.completed)
        lines.append(f"\n{completed} completed, {len(todos) - completed} remaining.")
        return "\n".join(lines)

    def create_todo(self, description: str) -> str:
        """Create a new todo."""
        todo = self.service.create_todo(description)
        return f'Created todo: "{todo.description}" (id: {todo.id})'

    def update_todo(self, todo_id: str, description: str) -> str:
        """Update a todo's description."""
        try:
            uid = uuid.UUID(todo_id)
        except ValueError:
            return f"Invalid todo ID: {todo_id}"

        todo = self.service.update_todo(uid, description)
        if not todo:
            return f"Todo not found: {todo_id}"
        return f'Updated todo to: "{todo.description}"'

    def delete_todo(self, todo_id: str) -> str:
        """Delete a todo."""
        try:
            uid = uuid.UUID(todo_id)
        except ValueError:
            return f"Invalid todo ID: {todo_id}"

        if self.service.delete_todo(uid):
            return f"Deleted todo: {todo_id}"
        return f"Todo not found: {todo_id}"

    def toggle_todo(self, todo_id: str) -> str:
        """Toggle a todo's completion status."""
        try:
            uid = uuid.UUID(todo_id)
        except ValueError:
            return f"Invalid todo ID: {todo_id}"

        todo = self.service.toggle_todo(uid)
        if not todo:
            return f"Todo not found: {todo_id}"

        status = "complete" if todo.completed else "incomplete"
        return f'Marked "{todo.description}" as {status}'

    def search_todos(self, query: str) -> str:
        """Search todos by description."""
        todos = self.service.list_todos()
        query_lower = query.lower()
        matches = [t for t in todos if query_lower in t.description.lower()]

        if not matches:
            return f'No todos found matching "{query}"'

        lines = [f'Found {len(matches)} todo(s) matching "{query}":']
        for i, todo in enumerate(matches, 1):
            status = "[x]" if todo.completed else "[ ]"
            lines.append(f"  {i}. {status} {todo.description} (id: {todo.id})")
        return "\n".join(lines)

    def get_tool_definitions(self) -> list[dict[str, Any]]:
        """Get OpenAI-compatible tool definitions."""
        return [
            {
                "type": "function",
                "function": {
                    "name": "list_todos",
                    "description": "List all todos for the user",
                    "parameters": {"type": "object", "properties": {}, "required": []},
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "create_todo",
                    "description": "Create a new todo item",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "description": {
                                "type": "string",
                                "description": "The todo description",
                            }
                        },
                        "required": ["description"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "update_todo",
                    "description": "Update a todo's description",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "todo_id": {
                                "type": "string",
                                "description": "The UUID of the todo to update",
                            },
                            "description": {
                                "type": "string",
                                "description": "The new description",
                            },
                        },
                        "required": ["todo_id", "description"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_todo",
                    "description": "Delete a todo",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "todo_id": {
                                "type": "string",
                                "description": "The UUID of the todo to delete",
                            }
                        },
                        "required": ["todo_id"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "toggle_todo",
                    "description": "Toggle a todo's completion status (complete/incomplete)",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "todo_id": {
                                "type": "string",
                                "description": "The UUID of the todo to toggle",
                            }
                        },
                        "required": ["todo_id"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "search_todos",
                    "description": "Search todos by description",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Search query",
                            }
                        },
                        "required": ["query"],
                    },
                },
            },
        ]

    def execute_tool(self, name: str, arguments: dict[str, Any]) -> str:
        """Execute a tool by name with arguments."""
        if name == "list_todos":
            return self.list_todos()
        elif name == "create_todo":
            return self.create_todo(arguments["description"])
        elif name == "update_todo":
            return self.update_todo(arguments["todo_id"], arguments["description"])
        elif name == "delete_todo":
            return self.delete_todo(arguments["todo_id"])
        elif name == "toggle_todo":
            return self.toggle_todo(arguments["todo_id"])
        elif name == "search_todos":
            return self.search_todos(arguments["query"])
        else:
            return f"Unknown tool: {name}"
