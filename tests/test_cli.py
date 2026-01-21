"""Integration tests for the CLI."""

import io
import sys
from contextlib import redirect_stdout

from todo.cli import run_cli
from todo.service import TodoService


def capture_output(service: TodoService, args: list[str]) -> tuple[str, int]:
    """Run CLI and capture output.

    Args:
        service: TodoService instance.
        args: CLI arguments.

    Returns:
        Tuple of (output string, exit code).
    """
    stdout = io.StringIO()
    with redirect_stdout(stdout):
        exit_code = run_cli(service, args)
    return stdout.getvalue().strip(), exit_code


def test_add_command() -> None:
    """Add command should add todo and show confirmation."""
    service = TodoService()
    output, code = capture_output(service, ["add", "Buy groceries"])
    assert code == 0
    assert "Added todo #1: Buy groceries" in output


def test_add_command_multiword() -> None:
    """Add command should handle multi-word descriptions."""
    service = TodoService()
    output, code = capture_output(service, ["add", "Buy", "organic", "groceries"])
    assert code == 0
    assert "Buy organic groceries" in output


def test_add_command_empty() -> None:
    """Add command with empty args should show error."""
    service = TodoService()
    output, code = capture_output(service, ["add", ""])
    assert code == 1
    assert "cannot be empty" in output


def test_list_command_empty() -> None:
    """List command with no todos should show friendly message."""
    service = TodoService()
    output, code = capture_output(service, ["list"])
    assert code == 0
    assert "No todos yet" in output


def test_list_command_with_todos() -> None:
    """List command should show all todos formatted."""
    service = TodoService()
    service.add_todo("First task")
    service.add_todo("Second task")
    output, code = capture_output(service, ["list"])
    assert code == 0
    assert "[ ] 1. First task" in output
    assert "[ ] 2. Second task" in output


def test_list_command_shows_completion_status() -> None:
    """List command should show [x] for completed todos."""
    service = TodoService()
    service.add_todo("Task")
    service.toggle_todo(1)
    output, code = capture_output(service, ["list"])
    assert code == 0
    assert "[x] 1. Task" in output


def test_update_command() -> None:
    """Update command should update and confirm."""
    service = TodoService()
    service.add_todo("Original")
    output, code = capture_output(service, ["update", "1", "Modified"])
    assert code == 0
    assert "Updated todo #1" in output


def test_update_command_not_found() -> None:
    """Update command with invalid ID should show error."""
    service = TodoService()
    output, code = capture_output(service, ["update", "999", "New"])
    assert code == 1
    assert "not found" in output


def test_delete_command() -> None:
    """Delete command should delete and confirm."""
    service = TodoService()
    service.add_todo("Task")
    output, code = capture_output(service, ["delete", "1"])
    assert code == 0
    assert "Deleted todo #1" in output


def test_delete_command_not_found() -> None:
    """Delete command with invalid ID should show error."""
    service = TodoService()
    output, code = capture_output(service, ["delete", "999"])
    assert code == 1
    assert "not found" in output


def test_toggle_command_to_complete() -> None:
    """Toggle command should mark todo complete."""
    service = TodoService()
    service.add_todo("Task")
    output, code = capture_output(service, ["toggle", "1"])
    assert code == 0
    assert "now complete" in output


def test_toggle_command_to_incomplete() -> None:
    """Toggle command should mark todo incomplete."""
    service = TodoService()
    service.add_todo("Task")
    service.toggle_todo(1)
    output, code = capture_output(service, ["toggle", "1"])
    assert code == 0
    assert "now incomplete" in output


def test_toggle_command_not_found() -> None:
    """Toggle command with invalid ID should show error."""
    service = TodoService()
    output, code = capture_output(service, ["toggle", "999"])
    assert code == 1
    assert "not found" in output


def test_no_command_shows_help() -> None:
    """No command should show help and return error code."""
    service = TodoService()
    output, code = capture_output(service, [])
    assert code == 1
    assert "usage:" in output.lower() or "positional arguments" in output.lower()


def test_full_workflow() -> None:
    """Test complete workflow from spec examples."""
    service = TodoService()

    # Add todos
    output, _ = capture_output(service, ["add", "Buy groceries"])
    assert "Added todo #1" in output

    output, _ = capture_output(service, ["add", "Write report"])
    assert "Added todo #2" in output

    # List todos
    output, _ = capture_output(service, ["list"])
    assert "[ ] 1. Buy groceries" in output
    assert "[ ] 2. Write report" in output

    # Toggle complete
    output, _ = capture_output(service, ["toggle", "1"])
    assert "now complete" in output

    output, _ = capture_output(service, ["list"])
    assert "[x] 1. Buy groceries" in output
    assert "[ ] 2. Write report" in output

    # Update todo
    output, _ = capture_output(service, ["update", "2", "Write quarterly report"])
    assert "Updated todo #2" in output

    # Delete todo
    output, _ = capture_output(service, ["delete", "1"])
    assert "Deleted todo #1" in output

    output, _ = capture_output(service, ["list"])
    assert "Buy groceries" not in output
    assert "[ ] 2. Write quarterly report" in output
