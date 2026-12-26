from app.core.config import settings
from app.llm.base import BaseLLMProvider
from app.llm.groq_provider import GroqProvider


def get_llm_provider() -> BaseLLMProvider:

    provider = settings.llm_provider.lower()

    if provider == "groq":
        return GroqProvider()

    raise ValueError(
        f"Unsupported LLM provider: {provider}"
    )