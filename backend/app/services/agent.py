"""AI agent service for chat functionality."""

import json
import os
from typing import Any

from openai import OpenAI
from sqlmodel import Session

from app.config import get_settings
from app.models import User, ChatMessage
from app.services.tools import TodoTools

settings = get_settings()

SYSTEM_PROMPT = """You are a helpful todo assistant. You help users manage their todo list through natural conversation.

Available actions:
- List existing todos (use list_todos)
- Create new todos (use create_todo)
- Mark todos as complete/incomplete (use toggle_todo)
- Update todo descriptions (use update_todo)
- Delete todos (use delete_todo)
- Search todos (use search_todos)

Guidelines:
- Be concise and helpful
- Always use the appropriate tool to perform actions
- Confirm actions you take by describing what was done
- If a request is ambiguous, ask for clarification
- When the user mentions a todo by description, first list todos to find the ID, then perform the action
- Format todo lists clearly when showing them
- Don't make up or hallucinate todo items - always use the tools to get real data"""


class AgentService:
    """AI agent for todo management."""

    def __init__(self, session: Session, user: User) -> None:
        """Initialize agent with session and user."""
        self.session = session
        self.user = user
        self.tools = TodoTools(session, user)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def _get_chat_history(self, limit: int = 20) -> list[dict[str, str]]:
        """Get recent chat history for context."""
        from sqlmodel import select

        statement = (
            select(ChatMessage)
            .where(ChatMessage.user_id == self.user.id)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
        )
        messages = list(self.session.exec(statement).all())
        messages.reverse()  # Oldest first

        return [{"role": m.role, "content": m.content} for m in messages]

    def _save_message(self, role: str, content: str) -> ChatMessage:
        """Save a message to the database."""
        message = ChatMessage(user_id=self.user.id, role=role, content=content)
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    def process_message(self, user_message: str) -> str:
        """Process a user message and return the assistant response."""
        # Save user message
        self._save_message("user", user_message)

        # Build messages for API
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(self._get_chat_history())

        # Call OpenAI API
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=self.tools.get_tool_definitions(),
            tool_choice="auto",
        )

        assistant_message = response.choices[0].message

        # Handle tool calls
        while assistant_message.tool_calls:
            # Add assistant message with tool calls
            messages.append(
                {
                    "role": "assistant",
                    "content": assistant_message.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments,
                            },
                        }
                        for tc in assistant_message.tool_calls
                    ],
                }
            )

            # Execute each tool call
            for tool_call in assistant_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                result = self.tools.execute_tool(function_name, function_args)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result,
                    }
                )

            # Get next response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=self.tools.get_tool_definitions(),
                tool_choice="auto",
            )
            assistant_message = response.choices[0].message

        # Get final response content
        response_content = assistant_message.content or "I processed your request."

        # Save assistant response
        self._save_message("assistant", response_content)

        return response_content
