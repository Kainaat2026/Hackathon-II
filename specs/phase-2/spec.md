# Feature Specification: Phase II - Full-Stack Web Todo App

**Version:** 1.0.0
**Status:** Draft
**Phase:** 2
**Date:** 2026-01-21

## Constitution Alignment

This specification adheres to:
- [x] Principle 1: Spec-Driven Development
- [x] Principle 2: Single Source of Truth
- [x] Principle 3: Incremental Evolution
- [x] Principle 4: Testable Deliverables
- [x] Principle 5: Clean Architecture

## Overview

Phase II evolves the todo application from an in-memory CLI to a full-stack web application.
The frontend uses Next.js with a modern React UI, the backend uses FastAPI with SQLModel ORM,
data is persisted in Neon Postgres, and authentication is handled via Better Auth with JWT.

## Technology Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14+ (App Router), React 18+, TypeScript, Tailwind CSS |
| Backend | FastAPI, Python 3.13+, SQLModel, Pydantic |
| Database | Neon Postgres (serverless) |
| Auth | Better Auth with JWT tokens |
| Deployment | Vercel (frontend), can be extended |

## User Stories

### US-101: User Registration

**As a** new user
**I want** to create an account with email and password
**So that** I can have my own private todo list

#### Acceptance Criteria

- [ ] AC-101.1: User can register with email and password
- [ ] AC-101.2: Email must be valid format and unique
- [ ] AC-101.3: Password must be at least 8 characters
- [ ] AC-101.4: Successful registration redirects to login
- [ ] AC-101.5: Duplicate email shows appropriate error

---

### US-102: User Login

**As a** registered user
**I want** to log in with my credentials
**So that** I can access my todos

#### Acceptance Criteria

- [ ] AC-102.1: User can log in with email and password
- [ ] AC-102.2: Successful login issues JWT token
- [ ] AC-102.3: Invalid credentials show error message
- [ ] AC-102.4: Logged-in user is redirected to todo list
- [ ] AC-102.5: JWT token is stored securely (httpOnly cookie)

---

### US-103: User Logout

**As a** logged-in user
**I want** to log out
**So that** my session is ended securely

#### Acceptance Criteria

- [ ] AC-103.1: User can log out via button/link
- [ ] AC-103.2: Logout clears JWT token
- [ ] AC-103.3: User is redirected to login page
- [ ] AC-103.4: Protected routes become inaccessible

---

### US-104: Add Todo (Web)

**As a** logged-in user
**I want** to add a new todo via the web interface
**So that** I can track my tasks

#### Acceptance Criteria

- [ ] AC-104.1: User can type todo description in input field
- [ ] AC-104.2: User can submit via button click or Enter key
- [ ] AC-104.3: New todo appears in list immediately (optimistic UI)
- [ ] AC-104.4: Todo is persisted to database
- [ ] AC-104.5: Empty description is prevented (disabled button)
- [ ] AC-104.6: Todo is associated with logged-in user only

---

### US-105: List Todos (Web)

**As a** logged-in user
**I want** to see all my todos
**So that** I can view my task list

#### Acceptance Criteria

- [ ] AC-105.1: Todo list loads on page visit
- [ ] AC-105.2: Each todo shows description and completion status
- [ ] AC-105.3: Completed todos have visual distinction (strikethrough/checkbox)
- [ ] AC-105.4: Empty state shows friendly message
- [ ] AC-105.5: User only sees their own todos (not other users')
- [ ] AC-105.6: Todos are ordered by creation date (newest first or by ID)

---

### US-106: Update Todo (Web)

**As a** logged-in user
**I want** to edit a todo's description
**So that** I can correct or refine my tasks

#### Acceptance Criteria

- [ ] AC-106.1: User can click to edit a todo inline or via modal
- [ ] AC-106.2: Changes are saved on blur/submit
- [ ] AC-106.3: Empty description is prevented
- [ ] AC-106.4: Update is persisted to database
- [ ] AC-106.5: User can only edit their own todos

---

### US-107: Delete Todo (Web)

**As a** logged-in user
**I want** to delete a todo
**So that** I can remove completed or unwanted tasks

#### Acceptance Criteria

- [ ] AC-107.1: User can delete via button/icon
- [ ] AC-107.2: Deletion is confirmed (optional) or immediate
- [ ] AC-107.3: Todo is removed from UI immediately
- [ ] AC-107.4: Todo is deleted from database
- [ ] AC-107.5: User can only delete their own todos

---

### US-108: Toggle Todo (Web)

**As a** logged-in user
**I want** to mark a todo as complete or incomplete
**So that** I can track my progress

#### Acceptance Criteria

- [ ] AC-108.1: User can toggle via checkbox click
- [ ] AC-108.2: Status change is reflected immediately in UI
- [ ] AC-108.3: Status is persisted to database
- [ ] AC-108.4: User can only toggle their own todos

---

### US-109: Protected Routes

**As a** system
**I want** to protect todo routes from unauthenticated access
**So that** user data remains private

#### Acceptance Criteria

- [ ] AC-109.1: Unauthenticated users are redirected to login
- [ ] AC-109.2: API endpoints return 401 for missing/invalid tokens
- [ ] AC-109.3: Expired tokens trigger re-authentication

## Functional Requirements

### FR-101: REST API Endpoints

The backend MUST provide these endpoints:

**Auth:**
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT
- `POST /api/auth/logout` - Logout and clear token
- `GET /api/auth/me` - Get current user info

**Todos:**
- `GET /api/todos` - List user's todos
- `POST /api/todos` - Create todo
- `PUT /api/todos/{id}` - Update todo
- `DELETE /api/todos/{id}` - Delete todo
- `PATCH /api/todos/{id}/toggle` - Toggle completion

### FR-102: Database Schema

**Users table:**
- `id`: UUID, primary key
- `email`: String, unique, not null
- `password_hash`: String, not null
- `created_at`: Timestamp

**Todos table:**
- `id`: UUID, primary key
- `user_id`: UUID, foreign key to users
- `description`: String, not null
- `completed`: Boolean, default false
- `created_at`: Timestamp
- `updated_at`: Timestamp

### FR-103: JWT Authentication

- Tokens expire after 24 hours
- Tokens contain user ID claim
- Tokens are validated on each protected request
- Refresh token mechanism (optional for Phase II)

### FR-104: Frontend Routes

- `/` - Landing/redirect to login or todos
- `/login` - Login page
- `/register` - Registration page
- `/todos` - Main todo list (protected)

## Non-Functional Requirements

### NFR-101: Security

- Passwords hashed with bcrypt (min cost 12)
- HTTPS in production
- CORS configured for frontend origin
- SQL injection prevention via ORM
- XSS prevention via React's default escaping

### NFR-102: Performance

- API response time < 200ms for CRUD operations
- Frontend initial load < 3 seconds
- Optimistic UI updates for better UX

### NFR-103: Code Quality

- TypeScript strict mode for frontend
- Python type hints for backend
- ESLint + Prettier for frontend
- Ruff for Python linting

### NFR-104: Environment Configuration

- Database URL via environment variable
- JWT secret via environment variable
- No hardcoded credentials

## Out of Scope (Phase II)

- Password reset/forgot password
- Email verification
- Social OAuth login
- Multiple todo lists/projects
- Due dates, priorities, tags
- Real-time sync (WebSockets)
- Mobile responsive (basic responsive OK)

## Dependencies

- Neon Postgres account (free tier)
- Vercel account for deployment (optional)

## API Examples

```bash
# Register
POST /api/auth/register
{"email": "user@example.com", "password": "securepass123"}
-> {"id": "uuid", "email": "user@example.com"}

# Login
POST /api/auth/login
{"email": "user@example.com", "password": "securepass123"}
-> {"access_token": "jwt...", "token_type": "bearer"}

# Create todo (with Authorization header)
POST /api/todos
{"description": "Buy groceries"}
-> {"id": "uuid", "description": "Buy groceries", "completed": false}

# List todos
GET /api/todos
-> [{"id": "uuid", "description": "Buy groceries", "completed": false}, ...]

# Toggle todo
PATCH /api/todos/{id}/toggle
-> {"id": "uuid", "description": "Buy groceries", "completed": true}
```

## UI Wireframe (Text)

```
+------------------------------------------+
|  Todo App                    [Logout]    |
+------------------------------------------+
|                                          |
|  [ Add a new todo...           ] [Add]   |
|                                          |
|  +------------------------------------+  |
|  | [ ] Buy groceries              [x] |  |
|  | [x] Write report               [x] |  |
|  | [ ] Call mom                   [x] |  |
|  +------------------------------------+  |
|                                          |
|  3 todos, 1 completed                    |
+------------------------------------------+
```

## Open Questions

None - specification is complete for Phase II core features.
