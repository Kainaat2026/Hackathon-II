"""Chat message model."""

import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Literal

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.models.user import User


class ChatMessage(SQLModel, table=True):
    """Chat message database model."""

    __tablename__ = "chat_messages"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)
    role: str = Field(description="user or assistant")
    content: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    user: "User" = Relationship()
