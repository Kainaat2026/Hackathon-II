# Tasks: Phase III - AI-Powered Todo Chatbot

**Version:** 1.0.0
**Plan Reference:** specs/phase-3/plan.md
**Spec Reference:** specs/phase-3/spec.md
**Date:** 2026-01-21

## Constitution Check

- [x] Tasks trace to plan items
- [x] Tasks are atomic and independently verifiable
- [x] Tasks follow dependency order

## Task Summary

| ID | Task | Status | AC Coverage |
|----|------|--------|-------------|
| T-301 | Add ChatMessage model | completed | FR-302 |
| T-302 | Create chat schemas | completed | FR-301 |
| T-303 | Add chat history endpoints | completed | AC-306.* |
| T-304 | Install OpenAI SDK | completed | NFR-301 |
| T-305 | Create agent service | completed | FR-304 |
| T-306 | Implement MCP tools | completed | FR-303 |
| T-307 | Implement chat message endpoint | completed | FR-301 |
| T-308 | Connect tools to agent | completed | AC-301-305.* |
| T-309 | Create ChatMessage component | completed | AC-307.3 |
| T-310 | Create ChatInput component | completed | AC-307.2 |
| T-311 | Create ChatPanel component | completed | AC-307.1 |
| T-312 | Update todos page layout | completed | AC-307.* |
| T-313 | Add chat API to frontend | completed | FR-301 |
| T-314 | Implement message sending | completed | AC-301-305.* |
| T-315 | Add loading states | completed | AC-307.4 |
| T-316 | Add clear history feature | completed | AC-306.4 |
| T-317 | Integration testing | completed | All AC |
| T-318 | Verify all acceptance criteria | completed | All AC |

## Tasks

### T-301: Add ChatMessage Model

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 3.1, FR-302

**Description:**
Create ChatMessage SQLModel with user relationship.

**Acceptance:**
- [ ] ChatMessage model with id, user_id, role, content, created_at
- [ ] role is "user" or "assistant"
- [ ] Foreign key relationship to User
- [ ] Table creates successfully

**Dependencies:**
- None (extends Phase II)

---

### T-302: Create Chat Schemas

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 3.1

**Description:**
Create Pydantic schemas for chat requests and responses.

**Acceptance:**
- [ ] ChatMessageResponse schema
- [ ] ChatRequest schema (user input)
- [ ] ChatResponse schema (with messages)

**Dependencies:**
- T-301

---

### T-303: Add Chat History Endpoints

**Status:** pending
**Priority:** high
**Traces to:** FR-301, AC-306.*

**Description:**
Implement GET and DELETE endpoints for chat history.

**Acceptance:**
- [ ] GET /api/chat/history returns user's messages
- [ ] DELETE /api/chat/history clears user's messages
- [ ] Both require authentication
- [ ] User scoping enforced

**Dependencies:**
- T-302

---

### T-304: Install OpenAI SDK

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 3.2

**Description:**
Add OpenAI SDK to backend dependencies.

**Acceptance:**
- [ ] openai package in pyproject.toml
- [ ] OPENAI_API_KEY in config
- [ ] SDK imports successfully

**Dependencies:**
- None

---

### T-305: Create Agent Service

**Status:** pending
**Priority:** high
**Traces to:** Plan Phase 3.2, FR-304

**Description:**
Create AI agent service with system prompt.

**Acceptance:**
- [ ] Agent initialized with OpenAI client
- [ ] System prompt defines todo assistant behavior
- [ ] Agent can process messages
- [ ] Agent returns responses

**Dependencies:**
- T-304

---

### T-306: Implement MCP Tools

**Status:** pending
**Priority:** high
**Traces to:** FR-303

**Description:**
Create tool functions for todo operations.

**Acceptance:**
- [ ] list_todos_tool - lists user's todos
- [ ] create_todo_tool - creates todo
- [ ] update_todo_tool - updates description
- [ ] delete_todo_tool - deletes todo
- [ ] toggle_todo_tool - toggles completion
- [ ] search_todos_tool - searches by query
- [ ] All tools are user-scoped

**Dependencies:**
- T-305

---

### T-307: Implement Chat Message Endpoint

**Status:** pending
**Priority:** high
**Traces to:** FR-301

**Description:**
Implement POST /api/chat/message endpoint.

**Acceptance:**
- [ ] Accepts user message
- [ ] Processes with agent
- [ ] Saves user and assistant messages to DB
- [ ] Returns assistant response

**Dependencies:**
- T-306

---

### T-308: Connect Tools to Agent

**Status:** pending
**Priority:** high
**Traces to:** AC-301-305.*

**Description:**
Wire MCP tools to the agent for execution.

**Acceptance:**
- [ ] Agent can call list_todos
- [ ] Agent can call create_todo
- [ ] Agent can call update_todo
- [ ] Agent can call delete_todo
- [ ] Agent can call toggle_todo
- [ ] Tool results returned to agent

**Dependencies:**
- T-307

---

### T-309: Create ChatMessage Component

**Status:** pending
**Priority:** high
**Traces to:** AC-307.3

**Description:**
Create React component for chat message bubble.

**Acceptance:**
- [ ] Renders message content
- [ ] Different styles for user/assistant
- [ ] Shows timestamp
- [ ] Handles long messages

**Dependencies:**
- None (frontend)

---

### T-310: Create ChatInput Component

**Status:** pending
**Priority:** high
**Traces to:** AC-307.2

**Description:**
Create text input component for sending messages.

**Acceptance:**
- [ ] Text input field
- [ ] Send button
- [ ] Enter key submits
- [ ] Disabled during loading

**Dependencies:**
- None (frontend)

---

### T-311: Create ChatPanel Component

**Status:** pending
**Priority:** high
**Traces to:** AC-307.1

**Description:**
Create container component for chat interface.

**Acceptance:**
- [ ] Contains message list and input
- [ ] Scrollable message area
- [ ] Auto-scrolls to bottom on new message
- [ ] Manages local message state

**Dependencies:**
- T-309, T-310

---

### T-312: Update Todos Page Layout

**Status:** pending
**Priority:** high
**Traces to:** AC-307.*

**Description:**
Modify todos page to include chat panel.

**Acceptance:**
- [ ] Split layout: todos on left, chat on right
- [ ] Responsive design (stack on mobile)
- [ ] Both panels functional

**Dependencies:**
- T-311

---

### T-313: Add Chat API to Frontend

**Status:** pending
**Priority:** high
**Traces to:** FR-301

**Description:**
Add chat API functions to frontend api.ts.

**Acceptance:**
- [ ] getHistory() function
- [ ] sendMessage() function
- [ ] clearHistory() function
- [ ] Proper typing

**Dependencies:**
- None (frontend)

---

### T-314: Implement Message Sending

**Status:** pending
**Priority:** high
**Traces to:** AC-301-305.*

**Description:**
Connect frontend chat to backend API.

**Acceptance:**
- [ ] Messages sent to API
- [ ] Responses displayed
- [ ] Chat history loads on mount
- [ ] Error handling

**Dependencies:**
- T-312, T-313

---

### T-315: Add Loading States

**Status:** pending
**Priority:** medium
**Traces to:** AC-307.4

**Description:**
Add loading indicators during AI responses.

**Acceptance:**
- [ ] Loading indicator while waiting
- [ ] Input disabled during loading
- [ ] Typing indicator or spinner

**Dependencies:**
- T-314

---

### T-316: Add Clear History Feature

**Status:** pending
**Priority:** medium
**Traces to:** AC-306.4

**Description:**
Allow users to clear their chat history.

**Acceptance:**
- [ ] Clear button in chat UI
- [ ] Confirmation prompt
- [ ] Calls DELETE endpoint
- [ ] UI updates after clear

**Dependencies:**
- T-314

---

### T-317: Integration Testing

**Status:** pending
**Priority:** medium
**Traces to:** Plan Phase 3.7

**Description:**
Test full conversation flows end-to-end.

**Acceptance:**
- [ ] Create todo via chat works
- [ ] List todos via chat works
- [ ] Toggle todo via chat works
- [ ] Delete todo via chat works
- [ ] Chat history persists

**Dependencies:**
- T-316

---

### T-318: Verify All Acceptance Criteria

**Status:** pending
**Priority:** high
**Traces to:** All User Stories

**Description:**
Manual verification of all acceptance criteria.

**Acceptance:**
- [ ] All AC-301.* verified (create via chat)
- [ ] All AC-302.* verified (list via chat)
- [ ] All AC-303.* verified (complete via chat)
- [ ] All AC-304.* verified (delete via chat)
- [ ] All AC-305.* verified (update via chat)
- [ ] All AC-306.* verified (history)
- [ ] All AC-307.* verified (UI)
- [ ] All AC-308.* verified (context)

**Dependencies:**
- T-317
