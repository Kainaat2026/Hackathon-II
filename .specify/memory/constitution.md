<!--
Sync Impact Report
==================
Version change: N/A → 1.0.0
Added sections: All (initial creation)
Removed sections: None
Modified principles: None (initial)
Templates requiring updates: N/A (initial creation)
Follow-up TODOs: None
-->

# Evolution of Todo - Project Constitution

**Version:** 1.0.0
**Ratification Date:** 2026-01-21
**Last Amended:** 2026-01-21

## Purpose

This constitution defines the non-negotiable principles, governance rules, and development
standards for the "Evolution of Todo" project. All AI-generated code, specifications, and
artifacts MUST comply with these principles.

## Project Overview

Evolution of Todo is a multi-phase hackathon project demonstrating AI-native, spec-driven
software development. The project evolves from a simple Python CLI todo app to a full-stack
web application with AI-powered chatbot capabilities.

### Phase Progression

- **Phase I:** Python in-memory console app (UV + Python 3.13+)
- **Phase II:** Full-stack web app (Next.js + FastAPI + Neon DB + Better Auth JWT)
- **Phase III:** AI chatbot (ChatKit UI + Agents SDK + MCP tools)

## Principles

### Principle 1: Spec-Driven Development

**Statement:** All implementation MUST follow the Specify → Plan → Tasks → Implement workflow.

**Rules:**
- NO manual coding is permitted; all code MUST be generated from approved specifications
- Every feature MUST have a specification with user stories and acceptance criteria BEFORE planning
- Plans MUST map directly to specification requirements
- Tasks MUST be traceable to plan items and specifications
- Implementation MUST NOT begin until tasks are approved

**Rationale:** Ensures consistent, documented, and auditable development process where the
engineer acts as system architect and AI generates implementation.

### Principle 2: Single Source of Truth

**Statement:** Specifications are the authoritative source for all requirements and behavior.

**Rules:**
- Specifications MUST be stored in `specs/` directory with version history
- Any conflict between code and spec MUST be resolved by updating code to match spec
- Specs MUST include user stories in "As a [role], I want [goal], so that [benefit]" format
- Acceptance criteria MUST be testable and unambiguous

**Rationale:** Prevents drift between intended and implemented behavior; enables AI to
generate correct code from clear requirements.

### Principle 3: Incremental Evolution

**Statement:** The project MUST evolve through defined phases without skipping steps.

**Rules:**
- Each phase MUST be fully functional before starting the next phase
- Phase transitions MUST preserve backward compatibility where applicable
- Feature progression follows: Basic → Intermediate → Advanced
- Core features (add, list, update, delete, toggle complete) MUST work before adding extensions

**Rationale:** Builds confidence through working software at each stage; prevents scope creep
and ensures solid foundations.

### Principle 4: Testable Deliverables

**Statement:** Every feature MUST have verifiable acceptance criteria and test coverage.

**Rules:**
- Acceptance criteria MUST be written before implementation
- Tests MUST validate acceptance criteria, not implementation details
- All public interfaces MUST have documented expected behavior
- Demo scenarios MUST be reproducible

**Rationale:** Enables validation that AI-generated code meets requirements; supports
continuous integration and deployment.

### Principle 5: Clean Architecture

**Statement:** Code structure MUST follow separation of concerns and maintainability standards.

**Rules:**
- Source code MUST reside in `src/` directory with logical module organization
- Dependencies MUST be explicitly declared and version-pinned
- No hardcoded configuration; use environment variables or config files
- Python code MUST follow PEP 8 and use type hints

**Rationale:** Supports phase evolution; enables AI to understand and modify codebase;
facilitates code review and debugging.

## Governance

### Amendment Procedure

1. Propose amendment with rationale in a specification document
2. Review impact on existing specifications and code
3. Update constitution with new version number
4. Propagate changes to dependent templates and artifacts
5. Document changes in Sync Impact Report

### Versioning Policy

- **MAJOR:** Backward-incompatible principle changes or removals
- **MINOR:** New principles added or existing principles materially expanded
- **PATCH:** Clarifications, wording improvements, non-semantic refinements

### Compliance Review

- All specifications MUST reference applicable constitution principles
- Code reviews MUST verify adherence to constitution principles
- Phase completion MUST include constitution compliance checklist

## Repository Structure

```
evolution-of-todo/
├── .specify/
│   ├── memory/
│   │   └── constitution.md
│   ├── templates/
│   │   ├── spec-template.md
│   │   ├── plan-template.md
│   │   ├── tasks-template.md
│   │   └── commands/
│   └── scripts/
├── specs/
│   ├── phase-1/
│   ├── phase-2/
│   └── phase-3/
├── src/
│   └── todo/
├── tests/
├── history/
│   └── prompts/
├── README.md
└── CLAUDE.md
```

## Technology Stack (By Phase)

### Phase I
- Python 3.13+
- UV package manager
- In-memory data storage

### Phase II
- Next.js (frontend)
- FastAPI (backend)
- SQLModel + Neon Postgres
- Better Auth JWT

### Phase III
- ChatKit UI
- OpenAI Agents SDK
- Official MCP SDK

## Definitions

- **Spec-Driven Development:** Development approach where specifications are written first
  and implementation is generated to match specifications exactly.
- **Constitution:** This document; the highest-authority governance artifact.
- **Specification:** A detailed description of a feature including user stories and
  acceptance criteria.
- **Plan:** A structured approach to implementing a specification.
- **Task:** An atomic unit of work derived from a plan.
