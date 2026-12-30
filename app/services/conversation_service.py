
from sqlalchemy.orm import Session

from app.llm.factory import get_llm_provider

from app.services.chat_history_service import (
    chat_history_service
)

from app.services.prompt_service import (
    build_conversation_prompt
)


class ConversationService:

    def __init__(self):
        self.llm_provider = get_llm_provider()

    def process_conversation(
        self,
        db: Session,
        session_id: str,
        question: str
    ):

        # 1. Retrieve conversation history
        history = chat_history_service.get_history(
            db,
            session_id
        )

        # 2. Trim conversation history
        trimmed_history = (
            chat_history_service.get_trimmed_history(
                history
            )
        )

        # 3. Convert messages into text
        history_text = "\n".join(
            [
                f"{message.type}: {message.content}"
                for message in trimmed_history
            ]
        )

        # 4. Build prompt
        prompt = build_conversation_prompt(
            question=question,
            conversation_history=history_text
        )

        system_prompt = (
            "You are an AI stock research assistant. "
            "Provide clear and balanced answers. "
            "Do not invent financial information."
        )

        # 5. Generate response
        result = self.llm_provider.generate(
            prompt=prompt,
            system_prompt=system_prompt
        )

        # 6. Save conversation to MySQL
        chat_history_service.save_conversation(
            db=db,
            session_id=session_id,
            question=question,
            answer=result.answer
        )

        # 7. Return response
        return {
            "session_id": session_id,
            "answer": result.answer,
            "provider": result.provider,
            "model": result.model,
            "usage": result.usage.model_dump(),
            "cost": result.cost.model_dump()
        }


conversation_service = ConversationService()
