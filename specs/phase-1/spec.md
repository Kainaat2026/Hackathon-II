# Feature Specification: Phase I - In-Memory CLI Todo App

**Version:** 1.0.0
**Status:** Draft
**Phase:** 1
**Date:** 2026-01-21

## Constitution Alignment

This specification adheres to:
- [x] Principle 1: Spec-Driven Development
- [x] Principle 2: Single Source of Truth
- [x] Principle 3: Incremental Evolution
- [x] Principle 4: Testable Deliverables
- [x] Principle 5: Clean Architecture

## Overview

Phase I delivers a Python command-line todo application with in-memory storage. The app
provides five core features: add, list, update, delete, and toggle complete. It serves
as the foundation for subsequent phases and demonstrates spec-driven development workflow.

## User Stories

### US-001: Add Todo Item

**As a** user
**I want** to add a new todo item with a description
**So that** I can track tasks I need to complete

#### Acceptance Criteria

- [x] AC-001.1: User can add a todo with a text description via CLI command
- [x] AC-001.2: Each todo is assigned a unique numeric ID automatically
- [x] AC-001.3: New todos are created with "incomplete" status by default
- [x] AC-001.4: System confirms successful creation with the assigned ID
- [x] AC-001.5: Empty descriptions are rejected with an error message

---

### US-002: List Todo Items

**As a** user
**I want** to view all my todo items
**So that** I can see what tasks I have

#### Acceptance Criteria

- [x] AC-002.1: User can list all todos via CLI command
- [x] AC-002.2: Each todo displays: ID, completion status, and description
- [x] AC-002.3: Completion status is visually indicated (e.g., [x] or [ ])
- [x] AC-002.4: Empty list displays a friendly "No todos yet" message
- [x] AC-002.5: Todos are displayed in order of creation (by ID)

---

### US-003: Update Todo Item

**As a** user
**I want** to update the description of an existing todo
**So that** I can correct or refine my tasks

#### Acceptance Criteria

- [x] AC-003.1: User can update a todo's description by specifying its ID
- [x] AC-003.2: System confirms successful update
- [x] AC-003.3: Non-existent ID returns an error message
- [x] AC-003.4: Empty description is rejected with an error message
- [x] AC-003.5: Update does not change completion status

---

### US-004: Delete Todo Item

**As a** user
**I want** to delete a todo item
**So that** I can remove tasks I no longer need

#### Acceptance Criteria

- [x] AC-004.1: User can delete a todo by specifying its ID
- [x] AC-004.2: System confirms successful deletion
- [x] AC-004.3: Non-existent ID returns an error message
- [x] AC-004.4: Deleted todo no longer appears in list

---

### US-005: Toggle Todo Completion

**As a** user
**I want** to mark a todo as complete or incomplete
**So that** I can track my progress

#### Acceptance Criteria

- [x] AC-005.1: User can toggle completion status by specifying todo ID
- [x] AC-005.2: Incomplete todos become complete, complete todos become incomplete
- [x] AC-005.3: System confirms the new status after toggle
- [x] AC-005.4: Non-existent ID returns an error message

## Functional Requirements

### FR-001: Command-Line Interface

The application MUST provide a CLI with the following commands:
- `add <description>` - Add a new todo
- `list` - List all todos
- `update <id> <description>` - Update todo description
- `delete <id>` - Delete a todo
- `toggle <id>` - Toggle completion status

### FR-002: In-Memory Storage

- Todos are stored in memory during application runtime
- Data does not persist between sessions (expected for Phase I)
- Storage supports standard CRUD operations

### FR-003: Todo Data Model

Each todo item contains:
- `id`: Unique positive integer, auto-incremented
- `description`: Non-empty string
- `completed`: Boolean, defaults to False

### FR-004: ID Generation

- IDs start at 1 and auto-increment
- IDs are never reused within a session
- IDs remain stable after deletions

## Non-Functional Requirements

### NFR-001: Python Version

- Application MUST run on Python 3.13+
- Use UV as package manager

### NFR-002: Code Quality

- Code MUST follow PEP 8 style guidelines
- All functions MUST have type hints
- Modules MUST have docstrings

### NFR-003: Error Handling

- Invalid commands display help/usage information
- All error messages are user-friendly (no stack traces for expected errors)

### NFR-004: Response Time

- All operations complete in under 100ms for up to 1000 items

## Out of Scope

- Data persistence (file/database storage)
- Multiple users
- Due dates or priorities
- Categories or tags
- Search or filter functionality
- Recurring tasks

## Dependencies

- Python 3.13+
- UV package manager
- No external runtime dependencies (standard library only)

## CLI Examples

```bash
# Add todos
$ python -m todo add "Buy groceries"
Added todo #1: Buy groceries

$ python -m todo add "Write report"
Added todo #2: Write report

# List todos
$ python -m todo list
[ ] 1. Buy groceries
[ ] 2. Write report

# Toggle complete
$ python -m todo toggle 1
Todo #1 is now complete

$ python -m todo list
[x] 1. Buy groceries
[ ] 2. Write report

# Update todo
$ python -m todo update 2 "Write quarterly report"
Updated todo #2

# Delete todo
$ python -m todo delete 1
Deleted todo #1

$ python -m todo list
[ ] 2. Write quarterly report
```

## Open Questions

None - specification is complete for Phase I core features.
