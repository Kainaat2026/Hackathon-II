"""Todo schemas."""

import uuid
from datetime import datetime

from pydantic import BaseModel, field_validator


class TodoCreate(BaseModel):
    """Schema for creating a todo."""

    description: str

    @field_validator("description")
    @classmethod
    def description_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Description cannot be empty")
        return v.strip()


class TodoUpdate(BaseModel):
    """Schema for updating a todo."""

    description: str

    @field_validator("description")
    @classmethod
    def description_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Description cannot be empty")
        return v.strip()


class TodoResponse(BaseModel):
    """Schema for todo response."""

    id: uuid.UUID
    description: str
    completed: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
