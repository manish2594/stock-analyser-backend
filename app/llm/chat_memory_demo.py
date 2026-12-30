
from langchain_groq import ChatGroq

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.chat_history import InMemoryChatMessageHistory

from langchain_core.runnables.history import (
    RunnableWithMessageHistory
)

from app.core.config import settings


# 1. Initialize Groq model
llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=settings.llm_temperature,
    max_tokens=settings.llm_max_completion_tokens,
    timeout=settings.llm_timeout,
    max_retries=settings.llm_max_retries
)


# 2. Create prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI stock research assistant. "
        "Use the conversation history to understand follow-up questions."
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])


# 3. Create LangChain chain
chain = prompt | llm


# 4. Store conversation histories
store = {}


def get_session_history(session_id: str):

    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


# 5. Attach memory to the chain
chat_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)


# 6. First conversation
session_id = "stock-session-001"

response1 = chat_chain.invoke(
    {"input": "Tell me about Tata Consultancy Services."},
    config={
        "configurable": {
            "session_id": session_id
        }
    }
)

print("\nFirst response:")
print(response1.content)


# 7. Follow-up question using the same session
response2 = chat_chain.invoke(
    {"input": "What are its major business risks?"},
    config={
        "configurable": {
            "session_id": session_id
        }
    }
)

print("\nSecond response:")
print(response2.content)
