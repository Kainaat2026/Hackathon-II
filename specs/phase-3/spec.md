# Feature Specification: Phase III - AI-Powered Todo Chatbot

**Version:** 1.0.0
**Status:** Draft
**Phase:** 3
**Date:** 2026-01-21

## Constitution Alignment

This specification adheres to:
- [x] Principle 1: Spec-Driven Development
- [x] Principle 2: Single Source of Truth
- [x] Principle 3: Incremental Evolution
- [x] Principle 4: Testable Deliverables
- [x] Principle 5: Clean Architecture

## Overview

Phase III adds an AI-powered chatbot interface to the todo application. Users can manage
their todos through natural language conversation. The chatbot uses OpenAI Agents SDK
with MCP (Model Context Protocol) tools to interact with the todo system. Chat history
is persisted to the database for continuity.

## Technology Stack

| Layer | Technology |
|-------|------------|
| Chat UI | ChatKit or custom React chat component |
| AI Agent | OpenAI Agents SDK |
| Tools | MCP SDK for todo operations |
| Backend | FastAPI (extended from Phase II) |
| Database | Neon Postgres (chat history + todos) |

## User Stories

### US-301: Natural Language Todo Creation

**As a** logged-in user
**I want** to create todos by typing natural language messages
**So that** I can quickly add tasks without using forms

#### Acceptance Criteria

- [ ] AC-301.1: User can type "Add buy groceries" to create a todo
- [ ] AC-301.2: User can type "Create a task to call mom" and it creates the todo
- [ ] AC-301.3: AI confirms the todo was created with its details
- [ ] AC-301.4: Multiple todos can be created in one message ("Add task 1 and task 2")
- [ ] AC-301.5: Ambiguous requests prompt for clarification

---

### US-302: Natural Language Todo Listing

**As a** logged-in user
**I want** to ask about my todos in natural language
**So that** I can get a conversational overview of my tasks

#### Acceptance Criteria

- [ ] AC-302.1: "Show my todos" lists all todos
- [ ] AC-302.2: "What tasks do I have?" shows the todo list
- [ ] AC-302.3: "How many todos are incomplete?" gives a count
- [ ] AC-302.4: AI formats the list in a readable way
- [ ] AC-302.5: Empty list gets a friendly response

---

### US-303: Natural Language Todo Completion

**As a** logged-in user
**I want** to mark todos complete through chat
**So that** I can update my progress conversationally

#### Acceptance Criteria

- [ ] AC-303.1: "Mark buy groceries as done" completes the matching todo
- [ ] AC-303.2: "Complete task 1" toggles completion by reference
- [ ] AC-303.3: "I finished the report" marks matching todo complete
- [ ] AC-303.4: AI confirms the status change
- [ ] AC-303.5: Non-matching request asks for clarification

---

### US-304: Natural Language Todo Deletion

**As a** logged-in user
**I want** to delete todos through chat
**So that** I can remove tasks conversationally

#### Acceptance Criteria

- [ ] AC-304.1: "Delete the groceries task" removes matching todo
- [ ] AC-304.2: "Remove all completed todos" batch deletes
- [ ] AC-304.3: AI confirms deletion
- [ ] AC-304.4: Ambiguous deletion requests ask for confirmation

---

### US-305: Natural Language Todo Update

**As a** logged-in user
**I want** to update todo descriptions through chat
**So that** I can modify tasks conversationally

#### Acceptance Criteria

- [ ] AC-305.1: "Change groceries to buy organic groceries" updates description
- [ ] AC-305.2: "Rename task 1 to new description" works
- [ ] AC-305.3: AI confirms the update with old and new values
- [ ] AC-305.4: Non-matching todo prompts for clarification

---

### US-306: Chat History Persistence

**As a** logged-in user
**I want** my chat history to be saved
**So that** I can see previous conversations when I return

#### Acceptance Criteria

- [ ] AC-306.1: Chat messages are stored in the database
- [ ] AC-306.2: Previous messages load when opening chat
- [ ] AC-306.3: Each user has separate chat history
- [ ] AC-306.4: Chat history can be cleared by user

---

### US-307: Chat Interface

**As a** logged-in user
**I want** a chat interface alongside my todo list
**So that** I can interact with both views

#### Acceptance Criteria

- [ ] AC-307.1: Chat panel is visible on the todos page
- [ ] AC-307.2: Messages appear in a scrollable thread
- [ ] AC-307.3: User messages and AI responses are visually distinct
- [ ] AC-307.4: Loading indicator shows when AI is responding
- [ ] AC-307.5: Error messages are displayed gracefully

---

### US-308: Context-Aware Responses

**As a** logged-in user
**I want** the AI to remember conversation context
**So that** I can have natural follow-up conversations

#### Acceptance Criteria

- [ ] AC-308.1: "Add another one called X" works after adding a todo
- [ ] AC-308.2: "Delete it" works after discussing a specific todo
- [ ] AC-308.3: Context is maintained within a session
- [ ] AC-308.4: AI can handle topic switches gracefully

## Functional Requirements

### FR-301: Chat API Endpoints

**Chat:**
- `GET /api/chat/history` - Get user's chat history
- `POST /api/chat/message` - Send message and get AI response
- `DELETE /api/chat/history` - Clear chat history

### FR-302: Chat Message Schema

**ChatMessage table:**
- `id`: UUID, primary key
- `user_id`: UUID, foreign key to users
- `role`: String ("user" | "assistant")
- `content`: Text
- `created_at`: Timestamp

### FR-303: MCP Tools

The AI agent MUST have access to these tools:

- `list_todos()` - List user's todos
- `create_todo(description)` - Create a new todo
- `update_todo(id, description)` - Update todo description
- `delete_todo(id)` - Delete a todo
- `toggle_todo(id)` - Toggle completion status
- `search_todos(query)` - Search todos by description

### FR-304: Agent System Prompt

The AI agent should:
- Be helpful and concise
- Focus on todo management
- Confirm actions taken
- Ask for clarification when needed
- Not hallucinate todo items

## Non-Functional Requirements

### NFR-301: Response Time

- AI responses should complete within 5 seconds
- Streaming responses preferred for better UX

### NFR-302: Security

- Chat API requires authentication
- Users can only access their own chat history
- Tool calls are scoped to user's todos only

### NFR-303: Error Handling

- API errors shown as friendly messages
- Tool failures handled gracefully by agent
- Rate limiting on chat endpoint

## Out of Scope (Phase III)

- Voice input/output
- Multi-language support
- Image/file attachments
- Collaborative features
- Advanced AI features (scheduling, reminders)

## Dependencies

- OpenAI API key
- Phase II backend running
- Neon Postgres (extended schema)

## Chat Examples

```
User: Add a task to buy milk
AI: Created todo: "buy milk"

User: Show my tasks
AI: You have 3 todos:
    1. [ ] buy milk
    2. [x] write report
    3. [ ] call mom

User: Mark the milk one as done
AI: Marked "buy milk" as complete

User: Delete all completed tasks
AI: Deleted 2 completed todos: "buy milk" and "write report"

User: What's left?
AI: You have 1 remaining todo:
    1. [ ] call mom
```

## UI Wireframe (Text)

```
+--------------------------------------------------+
|  Todo App                           [Logout]     |
+--------------------------------------------------+
|                    |                             |
|  MY TODOS          |  CHAT                       |
|  +--------------+  |  +----------------------+   |
|  | [ ] call mom |  |  | AI: How can I help?  |   |
|  +--------------+  |  |                      |   |
|                    |  | You: add buy groceries|   |
|  [+ Add todo]      |  |                      |   |
|                    |  | AI: Created "buy     |   |
|                    |  |     groceries"       |   |
|                    |  +----------------------+   |
|                    |  [ Type a message...   ]   |
+--------------------------------------------------+
```

## Open Questions

None - specification is complete for Phase III core features.
