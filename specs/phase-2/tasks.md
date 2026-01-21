# Tasks: Phase II - Full-Stack Web Todo App

**Version:** 1.0.0
**Plan Reference:** specs/phase-2/plan.md
**Spec Reference:** specs/phase-2/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Tasks trace to plan items
- [x] Tasks are atomic and independently verifiable
- [x] Tasks follow dependency order

## Task Summary

| ID | Task | Status | AC Coverage |
|----|------|--------|-------------|
| T-201 | Initialize backend project | completed | NFR-103 |
| T-202 | Configure database connection | completed | FR-102 |
| T-203 | Create User model | completed | FR-102 |
| T-204 | Create Todo model | completed | FR-102 |
| T-205 | Implement password hashing | completed | NFR-101 |
| T-206 | Implement JWT utilities | completed | FR-103 |
| T-207 | Create auth router (register) | completed | AC-101.* |
| T-208 | Create auth router (login) | completed | AC-102.* |
| T-209 | Create auth router (logout, me) | completed | AC-103.* |
| T-210 | Create auth middleware | completed | AC-109.* |
| T-211 | Create todo router (CRUD) | completed | AC-104-108.* |
| T-212 | Add user scoping to todos | completed | AC-105.5, AC-106.5 |
| T-213 | Initialize frontend project | completed | NFR-103 |
| T-214 | Configure Tailwind CSS | completed | NFR-103 |
| T-215 | Create API client | completed | FR-101 |
| T-216 | Build auth forms | completed | AC-101-103.* |
| T-217 | Implement auth state | completed | AC-102.5, AC-103.* |
| T-218 | Build todo list page | completed | AC-105.* |
| T-219 | Build add todo component | completed | AC-104.* |
| T-220 | Build todo item component | completed | AC-106-108.* |
| T-221 | Add protected routes | completed | AC-109.* |
| T-222 | Integration testing | completed | All AC |
| T-223 | Verify all acceptance criteria | completed | All AC |

## Tasks

### T-201: Initialize Backend Project

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 2.1

**Description:**
Create backend directory with FastAPI project structure using UV.

**Acceptance:**
- [ ] `backend/` directory exists
- [ ] `pyproject.toml` with FastAPI dependencies
- [ ] Basic FastAPI app runs on localhost:8000
- [ ] `/health` endpoint returns OK

**Dependencies:**
- None

---

### T-202: Configure Database Connection

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 2.1, FR-102

**Description:**
Set up SQLModel with Neon Postgres connection using environment variables.

**Acceptance:**
- [ ] DATABASE_URL read from environment
- [ ] SQLModel engine configured
- [ ] Connection pool settings appropriate for serverless
- [ ] `.env.example` file created

**Dependencies:**
- T-201

---

### T-203: Create User Model

**Status:** pending
**Priority:** high
**Traces to:** FR-102

**Description:**
Create SQLModel User model with id, email, password_hash, created_at.

**Acceptance:**
- [ ] User model with UUID primary key
- [ ] Email field unique and indexed
- [ ] password_hash field (not exposed in responses)
- [ ] created_at with default timestamp
- [ ] Table creates successfully in database

**Dependencies:**
- T-202

---

### T-204: Create Todo Model

**Status:** pending
**Priority:** high
**Traces to:** FR-102

**Description:**
Create SQLModel Todo model with user foreign key relationship.

**Acceptance:**
- [ ] Todo model with UUID primary key
- [ ] user_id foreign key to User
- [ ] description, completed, created_at, updated_at fields
- [ ] Relationship to User model
- [ ] Table creates successfully

**Dependencies:**
- T-203

---

### T-205: Implement Password Hashing

**Status:** pending
**Priority:** high
**Traces to:** NFR-101

**Description:**
Create password hashing utilities using bcrypt.

**Acceptance:**
- [ ] `hash_password(password)` function
- [ ] `verify_password(password, hash)` function
- [ ] bcrypt cost factor >= 12
- [ ] Unit tests pass

**Dependencies:**
- T-201

---

### T-206: Implement JWT Utilities

**Status:** pending
**Priority:** high
**Traces to:** FR-103

**Description:**
Create JWT token creation and validation utilities.

**Acceptance:**
- [ ] `create_access_token(user_id)` function
- [ ] `decode_token(token)` function returns user_id
- [ ] Token expiry configurable (default 24h)
- [ ] Invalid/expired tokens raise appropriate errors

**Dependencies:**
- T-205

---

### T-207: Create Auth Router (Register)

**Status:** pending
**Priority:** high
**Traces to:** US-101, AC-101.*

**Description:**
Implement POST /api/auth/register endpoint.

**Acceptance:**
- [ ] AC-101.1: Accepts email and password
- [ ] AC-101.2: Validates email format
- [ ] AC-101.3: Validates password length >= 8
- [ ] AC-101.4: Returns user data on success
- [ ] AC-101.5: Returns 400 for duplicate email

**Dependencies:**
- T-203, T-205

---

### T-208: Create Auth Router (Login)

**Status:** pending
**Priority:** high
**Traces to:** US-102, AC-102.*

**Description:**
Implement POST /api/auth/login endpoint.

**Acceptance:**
- [ ] AC-102.1: Accepts email and password
- [ ] AC-102.2: Returns JWT token on success
- [ ] AC-102.3: Returns 401 for invalid credentials
- [ ] AC-102.5: Sets httpOnly cookie with token

**Dependencies:**
- T-206, T-207

---

### T-209: Create Auth Router (Logout, Me)

**Status:** pending
**Priority:** high
**Traces to:** US-103, AC-103.*

**Description:**
Implement logout and current user endpoints.

**Acceptance:**
- [ ] POST /api/auth/logout clears cookie
- [ ] GET /api/auth/me returns current user
- [ ] Both require authentication

**Dependencies:**
- T-208

---

### T-210: Create Auth Middleware

**Status:** pending
**Priority:** high
**Traces to:** US-109, AC-109.*

**Description:**
Create FastAPI dependency for protected routes.

**Acceptance:**
- [ ] `get_current_user` dependency extracts user from token
- [ ] Returns 401 for missing token
- [ ] Returns 401 for invalid/expired token
- [ ] Works with both header and cookie auth

**Dependencies:**
- T-206

---

### T-211: Create Todo Router (CRUD)

**Status:** pending
**Priority:** high
**Traces to:** FR-101, AC-104-108.*

**Description:**
Implement todo CRUD endpoints.

**Acceptance:**
- [ ] GET /api/todos - list todos
- [ ] POST /api/todos - create todo
- [ ] PUT /api/todos/{id} - update todo
- [ ] DELETE /api/todos/{id} - delete todo
- [ ] PATCH /api/todos/{id}/toggle - toggle completion
- [ ] All endpoints require authentication

**Dependencies:**
- T-204, T-210

---

### T-212: Add User Scoping to Todos

**Status:** pending
**Priority:** high
**Traces to:** AC-105.5, AC-106.5, AC-107.5, AC-108.4

**Description:**
Ensure users can only access their own todos.

**Acceptance:**
- [ ] List only returns user's todos
- [ ] Update returns 404 for other user's todos
- [ ] Delete returns 404 for other user's todos
- [ ] Toggle returns 404 for other user's todos

**Dependencies:**
- T-211

---

### T-213: Initialize Frontend Project

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 2.4

**Description:**
Create Next.js project with TypeScript.

**Acceptance:**
- [ ] `frontend/` directory with Next.js 14+
- [ ] TypeScript configured (strict mode)
- [ ] App Router structure
- [ ] Dev server runs on localhost:3000

**Dependencies:**
- None

---

### T-214: Configure Tailwind CSS

**Status:** pending
**Priority:** medium
**Traces to:** NFR-103

**Description:**
Set up Tailwind CSS for styling.

**Acceptance:**
- [ ] Tailwind installed and configured
- [ ] Base styles applied
- [ ] Custom theme colors (optional)

**Dependencies:**
- T-213

---

### T-215: Create API Client

**Status:** pending
**Priority:** high
**Traces to:** FR-101

**Description:**
Create typed API client for backend communication.

**Acceptance:**
- [ ] Fetch wrapper with base URL config
- [ ] Automatic auth header/cookie handling
- [ ] Typed response handling
- [ ] Error handling utilities

**Dependencies:**
- T-213

---

### T-216: Build Auth Forms

**Status:** pending
**Priority:** high
**Traces to:** AC-101-103.*

**Description:**
Create login and registration pages with forms.

**Acceptance:**
- [ ] /login page with email/password form
- [ ] /register page with email/password form
- [ ] Form validation (client-side)
- [ ] Error message display
- [ ] Success redirects

**Dependencies:**
- T-214, T-215

---

### T-217: Implement Auth State

**Status:** pending
**Priority:** high
**Traces to:** AC-102.5, AC-103.*

**Description:**
Manage authentication state in frontend.

**Acceptance:**
- [ ] Auth context/provider
- [ ] Login/logout functions
- [ ] Current user state
- [ ] Token persistence (cookie)

**Dependencies:**
- T-216

---

### T-218: Build Todo List Page

**Status:** pending
**Priority:** high
**Traces to:** US-105, AC-105.*

**Description:**
Create main todo list page at /todos.

**Acceptance:**
- [ ] AC-105.1: Loads todos on mount
- [ ] AC-105.2: Shows description and status
- [ ] AC-105.3: Visual distinction for completed
- [ ] AC-105.4: Empty state message
- [ ] AC-105.6: Ordered by creation

**Dependencies:**
- T-217

---

### T-219: Build Add Todo Component

**Status:** pending
**Priority:** high
**Traces to:** US-104, AC-104.*

**Description:**
Create add todo input form component.

**Acceptance:**
- [ ] AC-104.1: Input field for description
- [ ] AC-104.2: Submit on button/Enter
- [ ] AC-104.3: Optimistic UI update
- [ ] AC-104.5: Disabled when empty

**Dependencies:**
- T-218

---

### T-220: Build Todo Item Component

**Status:** pending
**Priority:** high
**Traces to:** US-106-108, AC-106-108.*

**Description:**
Create todo item with toggle, edit, delete.

**Acceptance:**
- [ ] Toggle checkbox (AC-108.1-3)
- [ ] Edit inline or modal (AC-106.1-4)
- [ ] Delete button (AC-107.1-4)
- [ ] All actions persist to API

**Dependencies:**
- T-218

---

### T-221: Add Protected Routes

**Status:** pending
**Priority:** high
**Traces to:** US-109, AC-109.*

**Description:**
Implement route protection for /todos.

**Acceptance:**
- [ ] AC-109.1: Redirect to login if not authenticated
- [ ] Check auth on page load
- [ ] Handle expired tokens

**Dependencies:**
- T-217

---

### T-222: Integration Testing

**Status:** pending
**Priority:** medium
**Traces to:** Plan Phase 2.7

**Description:**
Test full user flows end-to-end.

**Acceptance:**
- [ ] Register → Login → Add Todo → Toggle → Delete flow works
- [ ] Error cases handled gracefully
- [ ] API and UI in sync

**Dependencies:**
- T-220, T-221

---

### T-223: Verify All Acceptance Criteria

**Status:** pending
**Priority:** high
**Traces to:** All User Stories

**Description:**
Manual verification of all acceptance criteria.

**Acceptance:**
- [ ] All AC-101.* verified (register)
- [ ] All AC-102.* verified (login)
- [ ] All AC-103.* verified (logout)
- [ ] All AC-104.* verified (add)
- [ ] All AC-105.* verified (list)
- [ ] All AC-106.* verified (update)
- [ ] All AC-107.* verified (delete)
- [ ] All AC-108.* verified (toggle)
- [ ] All AC-109.* verified (protected routes)

**Dependencies:**
- T-222
