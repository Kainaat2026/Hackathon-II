# Tasks: Phase I - In-Memory CLI Todo App

**Version:** 1.0.0
**Plan Reference:** specs/phase-1/plan.md
**Spec Reference:** specs/phase-1/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Tasks trace to plan items
- [x] Tasks are atomic and independently verifiable
- [x] Tasks follow dependency order

## Task Summary

| ID | Task | Status | AC Coverage |
|----|------|--------|-------------|
| T-001 | Initialize UV project | completed | NFR-001 |
| T-002 | Create package structure | completed | NFR-002 |
| T-003 | Implement Todo model | completed | FR-003 |
| T-004 | Implement TodoStorage class | completed | FR-002, FR-004 |
| T-005 | Implement TodoService class | completed | FR-001 |
| T-006 | Implement add operation | completed | AC-001.* |
| T-007 | Implement list operation | completed | AC-002.* |
| T-008 | Implement update operation | completed | AC-003.* |
| T-009 | Implement delete operation | completed | AC-004.* |
| T-010 | Implement toggle operation | completed | AC-005.* |
| T-011 | Implement CLI with argparse | completed | FR-001 |
| T-012 | Create entry point | completed | FR-001 |
| T-013 | Write unit tests | completed | NFR-002 |
| T-014 | Write integration tests | completed | All AC |
| T-015 | Verify all acceptance criteria | completed | All AC |

## Tasks

### T-001: Initialize UV Project

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 1, NFR-001

**Description:**
Initialize a new UV project with Python 3.13+ as the minimum version. Create
pyproject.toml with project metadata.

**Acceptance:**
- [x] `pyproject.toml` exists with correct Python version requirement
- [x] UV can resolve and install the project
- [x] Project name is "todo"

**Dependencies:**
- None

---

### T-002: Create Package Structure

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 1, AD-001

**Description:**
Create the src/todo/ package directory structure with __init__.py and placeholder
module files.

**Acceptance:**
- [x] `src/todo/__init__.py` exists
- [x] Module files created: models.py, storage.py, service.py, cli.py, __main__.py
- [x] Package is importable

**Dependencies:**
- T-001

---

### T-003: Implement Todo Model

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 2, FR-003

**Description:**
Create the Todo dataclass in models.py with id, description, and completed fields.
Include type hints and docstring.

**Acceptance:**
- [x] Todo dataclass with id: int, description: str, completed: bool
- [x] Default value for completed is False
- [x] Type hints present on all fields
- [x] Module docstring present

**Dependencies:**
- T-002

---

### T-004: Implement TodoStorage Class

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 3, FR-002, FR-004

**Description:**
Implement TodoStorage class with in-memory dictionary storage and CRUD methods.
IDs auto-increment starting from 1.

**Acceptance:**
- [x] Storage uses internal dictionary for todos
- [x] IDs start at 1 and auto-increment
- [x] IDs are never reused
- [x] Methods: add, get, get_all, update, delete, toggle
- [x] All methods have type hints

**Dependencies:**
- T-003

---

### T-005: Implement TodoService Class

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 4, FR-001

**Description:**
Implement TodoService class with business logic and validation. Returns structured
results with success/error information.

**Acceptance:**
- [x] Service validates non-empty descriptions
- [x] Service validates ID existence
- [x] Methods return success/error results
- [x] Service delegates to storage for data operations

**Dependencies:**
- T-004

---

### T-006: Implement Add Operation

**Status:** completed
**Priority:** high
**Traces to:** US-001, AC-001.*

**Description:**
Implement the add todo functionality end-to-end from CLI to storage.

**Acceptance:**
- [x] AC-001.1: Can add todo via CLI command `add <description>`
- [x] AC-001.2: Todo gets unique auto-incremented ID
- [x] AC-001.3: New todo has completed=False
- [x] AC-001.4: Success message shows assigned ID
- [x] AC-001.5: Empty description shows error

**Dependencies:**
- T-005

---

### T-007: Implement List Operation

**Status:** completed
**Priority:** high
**Traces to:** US-002, AC-002.*

**Description:**
Implement the list todos functionality with formatted output.

**Acceptance:**
- [x] AC-002.1: Can list via CLI command `list`
- [x] AC-002.2: Shows ID, status checkbox, description
- [x] AC-002.3: [x] for complete, [ ] for incomplete
- [x] AC-002.4: Empty list shows "No todos yet"
- [x] AC-002.5: Todos ordered by ID (creation order)

**Dependencies:**
- T-006

---

### T-008: Implement Update Operation

**Status:** completed
**Priority:** high
**Traces to:** US-003, AC-003.*

**Description:**
Implement the update todo description functionality.

**Acceptance:**
- [x] AC-003.1: Can update via `update <id> <description>`
- [x] AC-003.2: Success message confirms update
- [x] AC-003.3: Non-existent ID shows error
- [x] AC-003.4: Empty description shows error
- [x] AC-003.5: Update preserves completion status

**Dependencies:**
- T-007

---

### T-009: Implement Delete Operation

**Status:** completed
**Priority:** high
**Traces to:** US-004, AC-004.*

**Description:**
Implement the delete todo functionality.

**Acceptance:**
- [x] AC-004.1: Can delete via `delete <id>`
- [x] AC-004.2: Success message confirms deletion
- [x] AC-004.3: Non-existent ID shows error
- [x] AC-004.4: Deleted todo not in subsequent list

**Dependencies:**
- T-008

---

### T-010: Implement Toggle Operation

**Status:** completed
**Priority:** high
**Traces to:** US-005, AC-005.*

**Description:**
Implement the toggle completion status functionality.

**Acceptance:**
- [x] AC-005.1: Can toggle via `toggle <id>`
- [x] AC-005.2: Toggles between complete/incomplete
- [x] AC-005.3: Success message shows new status
- [x] AC-005.4: Non-existent ID shows error

**Dependencies:**
- T-009

---

### T-011: Implement CLI with Argparse

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 5, FR-001

**Description:**
Create CLI module using argparse with subcommands for all operations.

**Acceptance:**
- [x] Subcommands: add, list, update, delete, toggle
- [x] Help text for all commands
- [x] Invalid command shows usage

**Dependencies:**
- T-005

---

### T-012: Create Entry Point

**Status:** completed
**Priority:** high
**Traces to:** Plan Step 6

**Description:**
Create __main__.py to enable `python -m todo` invocation.

**Acceptance:**
- [x] `python -m todo` runs the application
- [x] `python -m todo --help` shows help

**Dependencies:**
- T-011

---

### T-013: Write Unit Tests

**Status:** completed
**Priority:** medium
**Traces to:** Plan Step 7, NFR-002

**Description:**
Write unit tests for models, storage, and service modules.

**Acceptance:**
- [x] Tests for Todo model creation
- [x] Tests for all TodoStorage methods
- [x] Tests for all TodoService methods including error cases
- [x] All tests pass

**Dependencies:**
- T-010

---

### T-014: Write Integration Tests

**Status:** completed
**Priority:** medium
**Traces to:** Plan Step 7

**Description:**
Write integration tests that exercise CLI end-to-end.

**Acceptance:**
- [x] Test add command output
- [x] Test list command output (empty and populated)
- [x] Test update command output
- [x] Test delete command output
- [x] Test toggle command output
- [x] Test error cases

**Dependencies:**
- T-013

---

### T-015: Verify All Acceptance Criteria

**Status:** completed
**Priority:** high
**Traces to:** All User Stories

**Description:**
Manual verification of all acceptance criteria by running through CLI examples
from the specification.

**Acceptance:**
- [x] All AC-001.* verified (add)
- [x] All AC-002.* verified (list)
- [x] All AC-003.* verified (update)
- [x] All AC-004.* verified (delete)
- [x] All AC-005.* verified (toggle)
- [x] CLI examples from spec work as documented

**Dependencies:**
- T-014
