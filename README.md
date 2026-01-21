# Evolution of Todo

A multi-phase hackathon project demonstrating AI-native, spec-driven software development.

## Project Overview

This project evolves from a simple Python CLI todo app to a full-stack web application
with AI-powered chatbot capabilities, built entirely through spec-driven development
where Claude Code generates all implementation from approved specifications.

### Phases

| Phase | Description | Stack |
|-------|-------------|-------|
| I | In-memory CLI todo app | Python 3.13+, UV |
| II | Full-stack web app | Next.js, FastAPI, Neon DB |
| III | AI chatbot | ChatKit UI, Agents SDK, MCP |

## Core Features

- **add** - Add a new todo item
- **list** - View all todos
- **update** - Update todo description
- **delete** - Remove a todo
- **toggle** - Mark complete/incomplete

## Getting Started

### Prerequisites

- Python 3.13+
- UV package manager

### Installation (Phase I)

```bash
# Clone the repository
git clone <repo-url>
cd evolution-of-todo

# Install with UV
uv sync
```

### Usage (Phase I)

```bash
# Add a todo
python -m todo add "Buy groceries"

# List all todos
python -m todo list

# Update a todo
python -m todo update 1 "Buy organic groceries"

# Toggle completion
python -m todo toggle 1

# Delete a todo
python -m todo delete 1
```

## Development Methodology

This project follows **Spec-Driven Development**:

1. **Specify** - Write detailed specifications with user stories and acceptance criteria
2. **Plan** - Design implementation approach and architecture
3. **Tasks** - Break down into atomic, traceable tasks
4. **Implement** - Generate code from approved specifications

No manual coding is permitted - all code is generated from specs.

## Repository Structure

```
evolution-of-todo/
├── .specify/           # Spec-Kit Plus configuration
│   ├── memory/         # Constitution and persistent context
│   └── templates/      # Spec, plan, task templates
├── specs/              # Feature specifications by phase
│   ├── phase-1/
│   ├── phase-2/
│   └── phase-3/
├── src/                # Source code
│   └── todo/           # Main application package
├── tests/              # Test files
├── history/            # Prompt history records
├── README.md           # This file
└── CLAUDE.md           # AI agent instructions
```

## Specifications

- [Constitution](.specify/memory/constitution.md) - Project principles and governance
- [Phase I Spec](specs/phase-1/spec.md) - CLI todo app specification
- [Phase I Plan](specs/phase-1/plan.md) - Implementation plan
- [Phase I Tasks](specs/phase-1/tasks.md) - Task breakdown

## License

MIT
