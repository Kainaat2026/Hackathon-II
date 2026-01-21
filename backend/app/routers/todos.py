"""Todo routes."""

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.database import get_session
from app.models import User
from app.schemas import TodoCreate, TodoUpdate, TodoResponse
from app.services.auth import get_current_user
from app.services.todo import TodoService

router = APIRouter(prefix="/api/todos", tags=["todos"])


def get_todo_service(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> TodoService:
    """Get TodoService dependency."""
    return TodoService(session, current_user)


@router.get("", response_model=list[TodoResponse])
def list_todos(
    service: Annotated[TodoService, Depends(get_todo_service)],
) -> list[TodoResponse]:
    """List all todos for the current user."""
    return service.list_todos()


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(
    todo_data: TodoCreate,
    service: Annotated[TodoService, Depends(get_todo_service)],
) -> TodoResponse:
    """Create a new todo."""
    return service.create_todo(todo_data.description)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: uuid.UUID,
    todo_data: TodoUpdate,
    service: Annotated[TodoService, Depends(get_todo_service)],
) -> TodoResponse:
    """Update a todo's description."""
    todo = service.update_todo(todo_id, todo_data.description)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found",
        )
    return todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: uuid.UUID,
    service: Annotated[TodoService, Depends(get_todo_service)],
) -> None:
    """Delete a todo."""
    if not service.delete_todo(todo_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found",
        )


@router.patch("/{todo_id}/toggle", response_model=TodoResponse)
def toggle_todo(
    todo_id: uuid.UUID,
    service: Annotated[TodoService, Depends(get_todo_service)],
) -> TodoResponse:
    """Toggle a todo's completion status."""
    todo = service.toggle_todo(todo_id)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found",
        )
    return todo
