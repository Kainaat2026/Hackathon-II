# Implementation Plan: Phase III - AI-Powered Todo Chatbot

**Version:** 1.0.0
**Spec Reference:** specs/phase-3/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Plan maps to approved specification
- [x] All acceptance criteria are addressable
- [x] Approach follows clean architecture principle

## Overview

This plan extends the Phase II application with an AI chatbot interface. The implementation
uses OpenAI Agents SDK for the AI agent, MCP tools for todo operations, and adds a chat
UI component to the frontend. Chat history is persisted in the database.

## Architecture Decisions

### AD-301: OpenAI Agents SDK

**Context:** Need an AI agent framework for natural language processing.
**Decision:** Use OpenAI Agents SDK for agent orchestration.
**Consequences:** Structured tool calling, conversation management, streaming support.

### AD-302: MCP Tools Architecture

**Context:** Need to expose todo operations to the AI agent.
**Decision:** Implement MCP-compatible tool functions that wrap existing todo service.
**Consequences:** Clean separation; reuses Phase II service layer; type-safe tool definitions.

### AD-303: Stateless Chat API

**Context:** Need scalable chat endpoint.
**Decision:** Stateless API that loads context from DB on each request.
**Consequences:** Horizontally scalable; no server-side session state.

### AD-304: Split-Panel UI

**Context:** Need to show both todos and chat.
**Decision:** Side-by-side layout with todo list and chat panel.
**Consequences:** Users can see updates in real-time; responsive design needed.

## Project Structure Changes

```
backend/
├── app/
│   ├── models/
│   │   └── chat.py           # NEW: ChatMessage model
│   ├── schemas/
│   │   └── chat.py           # NEW: Chat schemas
│   ├── routers/
│   │   └── chat.py           # NEW: Chat endpoints
│   ├── services/
│   │   ├── agent.py          # NEW: AI agent service
│   │   └── tools.py          # NEW: MCP tools
│   └── main.py               # Updated: include chat router

frontend/
├── app/
│   └── todos/
│       └── page.tsx          # Updated: add chat panel
├── components/
│   ├── ChatPanel.tsx         # NEW: Chat container
│   ├── ChatMessage.tsx       # NEW: Message bubble
│   └── ChatInput.tsx         # NEW: Message input
└── lib/
    └── api.ts                # Updated: chat API functions
```

## Component Design

### Backend Components

#### ChatMessage Model (`models/chat.py`)
- id, user_id, role, content, created_at
- Relationship to User

#### Chat Schemas (`schemas/chat.py`)
- `ChatMessageCreate`: role, content
- `ChatMessageResponse`: full message data
- `ChatRequest`: user message input
- `ChatResponse`: assistant response + messages

#### Agent Service (`services/agent.py`)
- Initialize OpenAI agent with system prompt
- Process user messages
- Execute tool calls
- Return responses

#### MCP Tools (`services/tools.py`)
- `list_todos_tool()` - Returns formatted todo list
- `create_todo_tool(description)` - Creates todo
- `update_todo_tool(id, description)` - Updates todo
- `delete_todo_tool(id)` - Deletes todo
- `toggle_todo_tool(id)` - Toggles completion
- `search_todos_tool(query)` - Searches by description

#### Chat Router (`routers/chat.py`)
- GET /api/chat/history - Load chat history
- POST /api/chat/message - Process message
- DELETE /api/chat/history - Clear history

### Frontend Components

#### ChatPanel (`components/ChatPanel.tsx`)
- Container for chat interface
- Manages message state
- Handles scroll behavior

#### ChatMessage (`components/ChatMessage.tsx`)
- Renders single message
- Different styles for user/assistant
- Timestamp display

#### ChatInput (`components/ChatInput.tsx`)
- Text input with send button
- Enter to send
- Loading state during AI response

## Implementation Phases

### Phase 3.1: Backend Chat Infrastructure
1. Add ChatMessage model
2. Create chat schemas
3. Add chat router with history endpoints
4. Run database migration

### Phase 3.2: AI Agent Setup
1. Install OpenAI SDK
2. Create agent service
3. Define system prompt
4. Implement tool definitions

### Phase 3.3: MCP Tools Implementation
1. Create tools module
2. Implement each tool function
3. Connect tools to agent
4. Test tool execution

### Phase 3.4: Chat API Integration
1. Implement POST /api/chat/message
2. Process with agent
3. Save messages to DB
4. Return response

### Phase 3.5: Frontend Chat UI
1. Create ChatMessage component
2. Create ChatInput component
3. Create ChatPanel container
4. Add to todos page

### Phase 3.6: Integration
1. Connect frontend to chat API
2. Implement message sending
3. Handle streaming (if supported)
4. Add error handling

### Phase 3.7: Polish
1. Loading states
2. Auto-scroll
3. Clear history
4. Responsive design

## Agent System Prompt

```
You are a helpful todo assistant. You help users manage their todo list through
natural conversation.

Available actions:
- Create new todos
- List existing todos
- Mark todos as complete/incomplete
- Update todo descriptions
- Delete todos
- Search todos

Guidelines:
- Be concise and helpful
- Confirm actions you take
- Ask for clarification if the request is ambiguous
- Only operate on the user's own todos
- Format todo lists clearly
```

## Data Flow

```
User Message → Chat API → Agent Service → Tool Execution
                                              ↓
                                         Todo Service
                                              ↓
Chat Response ← Save to DB ← Agent Response ← Tool Result
```

## Environment Variables (New)

```
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
```

## Testing Strategy

- **Unit tests:** Tool functions, message formatting
- **Integration tests:** Chat API with mock agent
- **E2E tests:** Full conversation flows

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| AI latency | Medium | Streaming responses, loading indicators |
| Tool failures | Medium | Graceful error handling in agent |
| Context limits | Low | Limit chat history in context |
| Cost | Medium | Use gpt-4o-mini, rate limiting |

## Dependencies

**Backend (new):**
- openai>=1.0.0
- openai-agents-sdk (or equivalent)

**Frontend:**
- No new dependencies
