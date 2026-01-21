"""Command-line interface for the todo application."""

import argparse
import sys

from todo.models import Todo
from todo.service import TodoService


def format_todo(todo: Todo) -> str:
    """Format a todo for display.

    Args:
        todo: The todo to format.

    Returns:
        Formatted string like "[x] 1. Description" or "[ ] 1. Description".
    """
    status = "[x]" if todo.completed else "[ ]"
    return f"{status} {todo.id}. {todo.description}"


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser with all subcommands.

    Returns:
        Configured ArgumentParser.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple in-memory todo application",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # add command
    add_parser = subparsers.add_parser("add", help="Add a new todo")
    add_parser.add_argument("description", nargs="+", help="Todo description")

    # list command
    subparsers.add_parser("list", help="List all todos")

    # update command
    update_parser = subparsers.add_parser("update", help="Update a todo")
    update_parser.add_argument("id", type=int, help="Todo ID")
    update_parser.add_argument("description", nargs="+", help="New description")

    # delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a todo")
    delete_parser.add_argument("id", type=int, help="Todo ID")

    # toggle command
    toggle_parser = subparsers.add_parser("toggle", help="Toggle todo completion")
    toggle_parser.add_argument("id", type=int, help="Todo ID")

    return parser


def run_cli(service: TodoService, args: list[str] | None = None) -> int:
    """Run the CLI with the given service and arguments.

    Args:
        service: The TodoService to use.
        args: Command-line arguments. Uses sys.argv if None.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    parser = create_parser()
    parsed = parser.parse_args(args)

    if parsed.command is None:
        parser.print_help()
        return 1

    if parsed.command == "add":
        description = " ".join(parsed.description)
        result = service.add_todo(description)
        print(result.message)
        return 0 if result.success else 1

    if parsed.command == "list":
        result = service.list_todos()
        if not result.data:
            print(result.message)
        else:
            for todo in result.data:
                print(format_todo(todo))
        return 0

    if parsed.command == "update":
        description = " ".join(parsed.description)
        result = service.update_todo(parsed.id, description)
        print(result.message)
        return 0 if result.success else 1

    if parsed.command == "delete":
        result = service.delete_todo(parsed.id)
        print(result.message)
        return 0 if result.success else 1

    if parsed.command == "toggle":
        result = service.toggle_todo(parsed.id)
        print(result.message)
        return 0 if result.success else 1

    parser.print_help()
    return 1


def main() -> None:
    """Main entry point for the CLI."""
    service = TodoService()
    sys.exit(run_cli(service))
