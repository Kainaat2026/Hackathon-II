# Evolution of Todo

A multi-phase hackathon project demonstrating AI-native, spec-driven software development. All code is generated from approved specifications using Claude Code.

## Project Overview

This project evolves from a simple Python CLI todo app to a full-stack web application with AI-powered chatbot capabilities.

| Phase | Description | Stack |
|-------|-------------|-------|
| I | In-memory CLI todo app | Python 3.13+, UV |
| II | Full-stack web app | Next.js 14, FastAPI, Neon Postgres |
| III | AI chatbot assistant | Groq LLM, Tool Calling |

## Features

- **User Authentication** - Register, login, logout with JWT tokens
- **Todo Management** - Create, list, update, delete, toggle todos
- **AI Chatbot** - Natural language todo management via chat
- **Real-time Sync** - Changes reflect immediately in the UI

## Quick Start

### Prerequisites

- Python 3.13+
- Node.js 18+
- [UV](https://docs.astral.sh/uv/) package manager
- [Neon](https://neon.tech) PostgreSQL database (free tier available)
- [Groq](https://console.groq.com) API key (free tier available)

### 1. Clone and Setup

```bash
git clone <repo-url>
cd evolution-of-todo
```

### 2. Backend Setup

```bash
cd backend

# Create environment file
cp .env.example .env
# Edit .env with your database URL and Groq API key

# Install dependencies
uv sync

# Run the server
uv run uvicorn app.main:app --reload
```

Backend runs at: http://localhost:8000

### 3. Frontend Setup

```bash
cd frontend

# Create environment file
cp .env.local.example .env.local

# Install dependencies
npm install

# Run the dev server
npm run dev
```

Frontend runs at: http://localhost:3000

## Environment Variables

### Backend (.env)

```bash
DATABASE_URL=postgresql://user:password@host/dbname
JWT_SECRET=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRY_HOURS=24
FRONTEND_URL=http://localhost:3000

# Groq API (Phase III)
GROQ_API_KEY=gsk_your-groq-api-key
GROQ_MODEL=llama-3.3-70b-versatile
```

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## API Reference

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login and get token |
| POST | `/api/auth/logout` | Logout and clear token |
| GET | `/api/auth/me` | Get current user |

### Todos

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/todos` | List all todos |
| POST | `/api/todos` | Create a todo |
| PUT | `/api/todos/{id}` | Update todo description |
| DELETE | `/api/todos/{id}` | Delete a todo |
| PATCH | `/api/todos/{id}/toggle` | Toggle completion |

### Chat (Phase III)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/chat/history` | Get chat history |
| POST | `/api/chat/message` | Send message to AI |
| DELETE | `/api/chat/history` | Clear chat history |

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | API health status |

## Project Structure

```
evolution-of-todo/
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── models/         # SQLModel database models
│   │   ├── routers/        # API route handlers
│   │   ├── schemas/        # Pydantic request/response schemas
│   │   ├── services/       # Business logic
│   │   ├── config.py       # Settings management
│   │   ├── database.py     # Database connection
│   │   └── main.py         # FastAPI app entry
│   └── tests/              # Backend tests
├── frontend/               # Next.js frontend
│   ├── app/                # App router pages
│   │   ├── login/          # Login page
│   │   ├── register/       # Registration page
│   │   └── todos/          # Main todo + chat page
│   ├── components/         # React components
│   └── lib/                # Utilities (API client, auth)
├── src/                    # Phase I CLI app
│   └── todo/               # CLI package
├── specs/                  # Feature specifications
│   ├── phase-1/            # CLI app spec
│   ├── phase-2/            # Web app spec
│   └── phase-3/            # AI chatbot spec
├── .specify/               # Spec-Kit Plus config
│   ├── memory/             # Constitution
│   └── templates/          # Document templates
└── history/                # Prompt history records
```

## Phase I: CLI Usage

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

## Phase III: AI Chat Commands

The AI assistant understands natural language. Try:

- "Add a todo to buy milk"
- "Show me my todos"
- "Mark the first one as done"
- "Delete all completed todos"
- "What tasks do I have left?"

## Development Methodology

This project follows **Spec-Driven Development (SDD)**:

1. **Specify** - Write detailed specifications with user stories and acceptance criteria
2. **Plan** - Design implementation approach and architecture
3. **Tasks** - Break down into atomic, traceable tasks
4. **Implement** - Generate code from approved specifications

All code is AI-generated from specs - no manual coding.

## Testing

### Backend Tests

```bash
cd backend
uv run pytest
```

### Phase I Tests

```bash
uv run pytest tests/
```

## Deployment

### Vercel (Frontend)

1. Connect your GitHub repo to Vercel
2. Set `NEXT_PUBLIC_API_URL` to your backend URL
3. Deploy

### Backend Deployment

The FastAPI backend can be deployed to:
- **Railway** - Simple Python deployment
- **Render** - Free tier available
- **Fly.io** - Global edge deployment

Set all environment variables in your deployment platform.

## Documentation

- [Constitution](.specify/memory/constitution.md) - Project principles
- [Phase I Spec](specs/phase-1/spec.md) - CLI app specification
- [Phase II Spec](specs/phase-2/spec.md) - Web app specification
- [Phase III Spec](specs/phase-3/spec.md) - AI chatbot specification

## License

MIT
