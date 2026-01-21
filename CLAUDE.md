# Claude Code Instructions

## Project: Evolution of Todo

This is an AI-native, spec-driven development project. All implementation MUST be
generated from approved specifications - no manual coding.

## Development Workflow

**ALWAYS follow: Specify → Plan → Tasks → Implement**

1. Read the constitution at `.specify/memory/constitution.md` for principles
2. Check specs in `specs/phase-N/` for current phase requirements
3. Follow the plan and tasks before writing any code
4. Generate code that satisfies acceptance criteria exactly

## Key Principles

1. **Spec-Driven Development** - No code without approved specs
2. **Single Source of Truth** - Specs are authoritative
3. **Incremental Evolution** - Complete each phase before moving on
4. **Testable Deliverables** - All features must have tests
5. **Clean Architecture** - Separation of concerns

## Current Phase: I

**Goal:** In-memory Python CLI todo app with 5 core features

**Specs Location:** `specs/phase-1/`
- `spec.md` - User stories and acceptance criteria
- `plan.md` - Architecture and implementation approach
- `tasks.md` - Ordered task breakdown

## Commands Reference (Phase I)

```bash
python -m todo add <description>      # Add todo
python -m todo list                   # List todos
python -m todo update <id> <desc>     # Update todo
python -m todo delete <id>            # Delete todo
python -m todo toggle <id>            # Toggle complete
```

## Code Style Requirements

- Python 3.13+ features allowed
- Type hints on all functions
- Docstrings on modules and classes
- PEP 8 compliance
- No external dependencies (Phase I)

## File Locations

| Purpose | Location |
|---------|----------|
| Constitution | `.specify/memory/constitution.md` |
| Templates | `.specify/templates/` |
| Specifications | `specs/phase-N/` |
| Source code | `src/todo/` |
| Tests | `tests/` |
| Prompt history | `history/prompts/` |

## Before Implementing

1. Verify task is in `tasks.md` with status=pending
2. Update task status to in_progress
3. Reference acceptance criteria from spec
4. Generate code that satisfies ALL criteria
5. Mark task completed after verification

## Testing

- Run tests: `uv run pytest`
- Coverage target: 90%+
- All AC must have corresponding tests
