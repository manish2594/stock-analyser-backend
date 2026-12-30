
from sqlalchemy.orm import Session

from app.models.chat_model import ChatSession, ChatMessage


def get_or_create_session(
    db: Session,
    session_id: str
):

    session = db.query(ChatSession).filter(
        ChatSession.session_id == session_id
    ).first()

    if session is None:

        session = ChatSession(
            session_id=session_id
        )

        db.add(session)
        db.commit()
        db.refresh(session)

    return session


def save_message(
    db: Session,
    session: ChatSession,
    role: str,
    content: str
):

    message = ChatMessage(
        session_id=session.id,
        role=role,
        content=content
    )

    try:
        db.add(message)
        db.commit()
        db.refresh(message)

        return message

    except Exception:
        db.rollback()
        raise


def get_messages(
    db: Session,
    session: ChatSession
):

    return (
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session.id)
        .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
        .all()
    )
