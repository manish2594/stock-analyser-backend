
from langchain_groq import ChatGroq

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.chat_history import InMemoryChatMessageHistory

from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableWithMessageHistory
)

from langchain_core.messages import trim_messages
from langchain_core.messages.utils import count_tokens_approximately

from app.core.config import settings


# --------------------------------------------------
# 1. Initialize Groq LLM
# --------------------------------------------------

llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=settings.llm_temperature,
    max_tokens=settings.llm_max_completion_tokens,
    timeout=settings.llm_timeout,
    max_retries=settings.llm_max_retries
)


# --------------------------------------------------
# 2. Create Prompt Template
# --------------------------------------------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI stock research assistant. "
        "Use the available conversation history to "
        "understand and answer follow-up questions."
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])


# --------------------------------------------------
# 3. Trim Conversation History
# --------------------------------------------------

def trim_chat_history(data):

    original_history = data["history"]

    trimmed_history = trim_messages(
        original_history,
        max_tokens=settings.chat_history_max_tokens,
        token_counter=count_tokens_approximately,
        strategy="last",
        include_system=False,
        start_on="human"
    )

    print("\n--- History Debugging ---")
    print("Original messages:", len(original_history))
    print("Trimmed messages:", len(trimmed_history))

    print(
        "Original estimated tokens:",
        count_tokens_approximately(original_history)
    )

    print(
        "Trimmed estimated tokens:",
        count_tokens_approximately(trimmed_history)
    )

    return trimmed_history


# --------------------------------------------------
# 4. Build LangChain Pipeline
# --------------------------------------------------

chain = (
    RunnablePassthrough.assign(
        history=trim_chat_history
    )
    | prompt
    | llm
)


# --------------------------------------------------
# 5. In-Memory Session Storage
# --------------------------------------------------

store = {}


def get_session_history(session_id: str):

    if session_id not in store:

        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


# --------------------------------------------------
# 6. Attach Conversation History
# --------------------------------------------------

chat_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)


# --------------------------------------------------
# 7. Execute Conversation
# --------------------------------------------------

session_id = "stock-session-001"

config = {
    "configurable": {
        "session_id": session_id
    }
}


# First request
print("\n========== FIRST REQUEST ==========")

response1 = chat_chain.invoke(
    {
        "input": "Explain the business model of TCS."
    },
    config=config
)

print("\nAI Response 1:")
print(response1.content)


# Second request
print("\n========== SECOND REQUEST ==========")

response2 = chat_chain.invoke(
    {
        "input": "What are its major business risks?"
    },
    config=config
)

print("\nAI Response 2:")
print(response2.content)


# Third request
print("\n========== THIRD REQUEST ==========")

response3 = chat_chain.invoke(
    {
        "input": "How can TCS improve its business growth?"
    },
    config=config
)

print("\nAI Response 3:")
print(response3.content)


# --------------------------------------------------
# 8. Inspect Complete Stored History
# --------------------------------------------------

print("\n========== COMPLETE CHAT HISTORY ==========")

history = store[session_id].messages

for index, message in enumerate(history, start=1):

    print(f"\nMessage {index}")
    print("Role:", type(message).__name__)
    print("Content:", message.content)


print("\nTotal stored messages:", len(history))
