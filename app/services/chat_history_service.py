
from sqlalchemy.orm import Session

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    trim_messages
)

from langchain_core.messages.utils import count_tokens_approximately

from app.core.config import settings
from app.repositories.chat_repository import (
    get_or_create_session,
    get_messages,
    save_message
)


class ChatHistoryService:

    def get_history(
        self,
        db: Session,
        session_id: str
    ):

        session = get_or_create_session(
            db,
            session_id
        )

        db_messages = get_messages(
            db,
            session
        )

        messages = []

        for message in db_messages:

            if message.role == "human":
                messages.append(
                    HumanMessage(content=message.content)
                )

            elif message.role == "ai":
                messages.append(
                    AIMessage(content=message.content)
                )

        return messages

    def get_trimmed_history(
        self,
        messages
    ):

        return trim_messages(
            messages,
            max_tokens=settings.chat_history_max_tokens,
            token_counter=count_tokens_approximately,
            strategy="last",
            include_system=False,
            start_on="human"
        )

    def save_conversation(
        self,
        db: Session,
        session_id: str,
        question: str,
        answer: str
    ):

        session = get_or_create_session(
            db,
            session_id
        )

        save_message(
            db,
            session,
            "human",
            question
        )

        save_message(
            db,
            session,
            "ai",
            answer
        )


chat_history_service = ChatHistoryService()
