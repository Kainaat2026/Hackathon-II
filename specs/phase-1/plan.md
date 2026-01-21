# Implementation Plan: Phase I - In-Memory CLI Todo App

**Version:** 1.0.0
**Spec Reference:** specs/phase-1/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Plan maps to approved specification
- [x] All acceptance criteria are addressable
- [x] Approach follows clean architecture principle

## Overview

This plan describes how to implement the Phase I in-memory CLI todo application.
The architecture separates concerns into three layers: CLI (presentation), service
(business logic), and storage (data). This clean separation enables easy extension
in later phases.

## Architecture Decisions

### AD-001: Module Structure

**Context:** Need to organize code for maintainability and future phase evolution.
**Decision:** Use a package structure with separate modules for CLI, models, service, and storage.
**Consequences:** Clear separation of concerns; easy to swap storage layer in Phase II.

### AD-002: CLI Framework

**Context:** Need to parse commands and arguments from command line.
**Decision:** Use Python's built-in `argparse` module (no external dependencies).
**Consequences:** Zero dependencies; sufficient for Phase I; can upgrade to `click` or `typer` later.

### AD-003: In-Memory Storage Pattern

**Context:** Need simple storage that can be replaced with database in Phase II.
**Decision:** Implement storage as a class with CRUD methods and internal dictionary.
**Consequences:** Easy to create interface/protocol for swappable storage backends.

## Component Design

### Component: Models (`models.py`)

**Purpose:** Define data structures for the application
**Responsibilities:**
- Define `Todo` dataclass with id, description, completed fields
- Provide type-safe data representation

**Interfaces:**
```python
@dataclass
class Todo:
    id: int
    description: str
    completed: bool = False
```

### Component: Storage (`storage.py`)

**Purpose:** Handle data persistence (in-memory for Phase I)
**Responsibilities:**
- Store todos in memory
- Provide CRUD operations
- Manage ID generation

**Interfaces:**
```python
class TodoStorage:
    def add(self, description: str) -> Todo
    def get(self, id: int) -> Todo | None
    def get_all(self) -> list[Todo]
    def update(self, id: int, description: str) -> Todo | None
    def delete(self, id: int) -> bool
    def toggle(self, id: int) -> Todo | None
```

### Component: Service (`service.py`)

**Purpose:** Business logic and validation
**Responsibilities:**
- Validate inputs (non-empty descriptions, valid IDs)
- Coordinate storage operations
- Format responses

**Interfaces:**
```python
class TodoService:
    def add_todo(self, description: str) -> Result
    def list_todos(self) -> Result
    def update_todo(self, id: int, description: str) -> Result
    def delete_todo(self, id: int) -> Result
    def toggle_todo(self, id: int) -> Result
```

### Component: CLI (`cli.py`)

**Purpose:** Command-line interface and argument parsing
**Responsibilities:**
- Parse commands and arguments
- Route to appropriate service methods
- Display formatted output

### Component: Main Entry (`__main__.py`)

**Purpose:** Application entry point
**Responsibilities:**
- Initialize components
- Wire dependencies
- Run CLI

## Implementation Approach

### Step 1: Project Setup

1. Initialize UV project with Python 3.13+
2. Create package structure under `src/todo/`
3. Configure `pyproject.toml`

### Step 2: Core Models

1. Create `models.py` with Todo dataclass
2. Add type hints and docstrings

### Step 3: Storage Layer

1. Create `storage.py` with TodoStorage class
2. Implement in-memory dictionary storage
3. Implement ID auto-increment

### Step 4: Service Layer

1. Create `service.py` with TodoService class
2. Implement validation logic
3. Implement all five operations with proper error handling

### Step 5: CLI Layer

1. Create `cli.py` with argparse setup
2. Define subcommands: add, list, update, delete, toggle
3. Wire CLI to service layer

### Step 6: Entry Point

1. Create `__main__.py` for `python -m todo` invocation
2. Wire all components together

### Step 7: Testing

1. Create test structure under `tests/`
2. Write unit tests for each component
3. Write integration tests for CLI

## Data Model

```
Todo
├── id: int (positive, auto-incremented, unique)
├── description: str (non-empty)
└── completed: bool (default: False)
```

## Error Handling

| Error Condition | User Message |
|-----------------|--------------|
| Empty description | "Error: Description cannot be empty" |
| Todo not found | "Error: Todo #{id} not found" |
| Invalid ID format | "Error: ID must be a positive integer" |
| Unknown command | Display help/usage |

## Testing Strategy

- **Unit tests for:** models, storage, service
- **Integration tests for:** CLI end-to-end scenarios
- **Test coverage target:** 90%+

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Scope creep | Medium | Strict adherence to spec; defer features to later phases |
| Complex CLI | Low | Use simple argparse; avoid over-engineering |

## File Structure

```
src/
└── todo/
    ├── __init__.py
    ├── __main__.py
    ├── cli.py
    ├── models.py
    ├── service.py
    └── storage.py
tests/
├── __init__.py
├── test_models.py
├── test_storage.py
├── test_service.py
└── test_cli.py
pyproject.toml
```
