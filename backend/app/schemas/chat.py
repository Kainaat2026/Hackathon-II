"""Chat schemas."""

import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class ChatMessageResponse(BaseModel):
    """Schema for chat message response."""

    id: uuid.UUID
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatRequest(BaseModel):
    """Schema for chat request."""

    message: str


class ChatResponse(BaseModel):
    """Schema for chat response."""

    response: str
    messages: list[ChatMessageResponse]
