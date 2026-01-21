# Implementation Plan: Phase II - Full-Stack Web Todo App

**Version:** 1.0.0
**Spec Reference:** specs/phase-2/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Plan maps to approved specification
- [x] All acceptance criteria are addressable
- [x] Approach follows clean architecture principle

## Overview

This plan describes the implementation of Phase II, transforming the todo app into a
full-stack web application. The architecture consists of a Next.js frontend and FastAPI
backend, with Neon Postgres for persistence and Better Auth for JWT authentication.

## Architecture Decisions

### AD-201: Monorepo Structure

**Context:** Need to organize frontend and backend code.
**Decision:** Use a monorepo with `frontend/` and `backend/` directories.
**Consequences:** Simplified development; shared tooling; single git history.

### AD-202: Next.js App Router

**Context:** Need modern React framework with routing.
**Decision:** Use Next.js 14+ with App Router for frontend.
**Consequences:** Server components, layouts, loading states built-in.

### AD-203: FastAPI + SQLModel

**Context:** Need Python backend with ORM.
**Decision:** Use FastAPI for API, SQLModel for ORM (combines SQLAlchemy + Pydantic).
**Consequences:** Type-safe models, automatic OpenAPI docs, async support.

### AD-204: Better Auth

**Context:** Need authentication with JWT.
**Decision:** Use Better Auth library for auth flows.
**Consequences:** Pre-built auth flows, JWT handling, secure defaults.

### AD-205: Neon Postgres

**Context:** Need serverless database.
**Decision:** Use Neon Postgres (serverless, free tier available).
**Consequences:** No server management, auto-scaling, connection pooling.

## Project Structure

```
phase-2/
├── frontend/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── login/
│   │   │   └── page.tsx
│   │   ├── register/
│   │   │   └── page.tsx
│   │   └── todos/
│   │       └── page.tsx
│   ├── components/
│   │   ├── TodoList.tsx
│   │   ├── TodoItem.tsx
│   │   ├── AddTodo.tsx
│   │   └── AuthForm.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   └── auth.ts
│   ├── package.json
│   └── tailwind.config.js
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   └── todo.py
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   └── todos.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   └── todo.py
│   │   └── services/
│   │       ├── __init__.py
│   │       ├── auth.py
│   │       └── todo.py
│   ├── tests/
│   ├── pyproject.toml
│   └── .env.example
│
└── docker-compose.yml (optional local dev)
```

## Component Design

### Backend Components

#### Models (`models/`)
- `User`: id, email, password_hash, created_at
- `Todo`: id, user_id, description, completed, created_at, updated_at

#### Schemas (`schemas/`)
- Request/response Pydantic models
- `UserCreate`, `UserLogin`, `UserResponse`
- `TodoCreate`, `TodoUpdate`, `TodoResponse`

#### Routers (`routers/`)
- `auth.py`: /api/auth/* endpoints
- `todos.py`: /api/todos/* endpoints

#### Services (`services/`)
- `auth.py`: password hashing, JWT creation/validation
- `todo.py`: CRUD operations with user scoping

### Frontend Components

#### Pages (`app/`)
- `page.tsx`: Landing, redirect based on auth
- `login/page.tsx`: Login form
- `register/page.tsx`: Registration form
- `todos/page.tsx`: Main todo list (protected)

#### Components (`components/`)
- `TodoList`: Container for todo items
- `TodoItem`: Single todo with toggle, edit, delete
- `AddTodo`: Input form for new todos
- `AuthForm`: Reusable login/register form

#### Lib (`lib/`)
- `api.ts`: Fetch wrapper with auth headers
- `auth.ts`: Token management, auth state

## Implementation Phases

### Phase 2.1: Backend Setup
1. Initialize FastAPI project with UV
2. Configure SQLModel and database connection
3. Create User and Todo models
4. Set up Alembic for migrations (optional)

### Phase 2.2: Auth Implementation
1. Implement password hashing (bcrypt)
2. Create JWT utilities
3. Build auth endpoints (register, login, logout, me)
4. Add auth middleware/dependencies

### Phase 2.3: Todo API
1. Create todo CRUD endpoints
2. Add user scoping (user can only access own todos)
3. Implement toggle endpoint
4. Add request validation

### Phase 2.4: Frontend Setup
1. Initialize Next.js project
2. Configure Tailwind CSS
3. Set up project structure
4. Create API client utilities

### Phase 2.5: Auth UI
1. Build login page
2. Build registration page
3. Implement auth state management
4. Add protected route logic

### Phase 2.6: Todo UI
1. Build todo list page
2. Implement add todo form
3. Build todo item component (toggle, edit, delete)
4. Add optimistic updates

### Phase 2.7: Integration & Testing
1. Connect frontend to backend
2. Test all user flows
3. Add error handling
4. Polish UI/UX

## Data Flow

```
User Action → React Component → API Client → FastAPI Router
                                                   ↓
                                            Service Layer
                                                   ↓
                                            SQLModel/DB
                                                   ↓
Response ← React Component ← API Client ← FastAPI Router
```

## Security Implementation

| Concern | Solution |
|---------|----------|
| Password storage | bcrypt hash, cost=12 |
| JWT security | httpOnly cookie, short expiry |
| CORS | Whitelist frontend origin |
| SQL injection | SQLModel parameterized queries |
| XSS | React default escaping |
| CSRF | SameSite cookie + token |

## Environment Variables

**Backend (.env):**
```
DATABASE_URL=postgresql://...@neon.tech/todo
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRY_HOURS=24
FRONTEND_URL=http://localhost:3000
```

**Frontend (.env.local):**
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Testing Strategy

- **Backend unit tests:** Models, services, auth utilities
- **Backend integration tests:** API endpoints with test database
- **Frontend component tests:** React Testing Library
- **E2E tests:** (Optional) Playwright for full flows

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Neon cold starts | Medium | Connection pooling, keep-alive |
| JWT token theft | High | httpOnly cookies, short expiry |
| CORS issues | Medium | Proper configuration, testing |
| State sync | Medium | Optimistic updates, error handling |

## Dependencies

**Backend:**
- fastapi
- uvicorn
- sqlmodel
- psycopg2-binary (or asyncpg)
- python-jose (JWT)
- passlib[bcrypt]
- python-multipart

**Frontend:**
- next
- react
- typescript
- tailwindcss
- js-cookie (if needed)
