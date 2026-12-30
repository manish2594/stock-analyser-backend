
from langchain_core.prompts import ChatPromptTemplate


def build_conversation_prompt(
    question: str,
    conversation_history: str
) -> str:

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an AI stock research assistant.

            Answer questions clearly and accurately.
            Use previous conversation context when relevant.
            Do not invent financial information.
            """
        ),
        (
            "human",
            """
            Previous conversation:

            {history}

            Current question:

            {question}
            """
        )
    ])

    formatted_prompt = prompt.format(
        history=conversation_history,
        question=question
    )

    return formatted_prompt
