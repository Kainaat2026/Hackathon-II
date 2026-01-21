"""Chat routes."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import User, ChatMessage
from app.schemas import ChatMessageResponse, ChatRequest, ChatResponse
from app.services.auth import get_current_user
from app.services.agent import AgentService

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.get("/history", response_model=list[ChatMessageResponse])
def get_chat_history(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
    limit: int = 50,
) -> list[ChatMessage]:
    """Get chat history for the current user."""
    statement = (
        select(ChatMessage)
        .where(ChatMessage.user_id == current_user.id)
        .order_by(ChatMessage.created_at.asc())
        .limit(limit)
    )
    return list(session.exec(statement).all())


@router.post("/message", response_model=ChatResponse)
def send_message(
    request: ChatRequest,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> ChatResponse:
    """Send a message and get AI response."""
    if not request.message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be empty",
        )

    try:
        agent = AgentService(session, current_user)
        response = agent.process_message(request.message.strip())

        # Get updated history
        statement = (
            select(ChatMessage)
            .where(ChatMessage.user_id == current_user.id)
            .order_by(ChatMessage.created_at.asc())
            .limit(50)
        )
        messages = list(session.exec(statement).all())

        return ChatResponse(response=response, messages=messages)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}",
        )


@router.delete("/history", status_code=status.HTTP_204_NO_CONTENT)
def clear_chat_history(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> None:
    """Clear chat history for the current user."""
    statement = select(ChatMessage).where(ChatMessage.user_id == current_user.id)
    messages = session.exec(statement).all()
    for message in messages:
        session.delete(message)
    session.commit()
