
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.chat_schema import ChatRequest

from app.services.conversation_service import (
    conversation_service
)


router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)


@router.post("/message")
def chat_message(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    return conversation_service.process_conversation(
        db=db,
        session_id=request.session_id,
        question=request.question
    )
