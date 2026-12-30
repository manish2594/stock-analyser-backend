
from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from app.core.config import settings


llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=settings.llm_temperature,
    max_tokens=settings.llm_max_completion_tokens
)


messages = [
    SystemMessage(
        content="You are a stock market research assistant."
    ),
    HumanMessage(
        content="Explain Tata Consultancy Services in simple terms."
    )
]


response = llm.invoke(messages)

print(response.content)
