import logging

from groq import (
    Groq,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    InternalServerError
)

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
    before_sleep_log
)

from app.core.config import settings
from app.llm.base import BaseLLMProvider
from app.llm.schemas import LLMResponse, TokenUsage


class GroqProvider(BaseLLMProvider):

    def __init__(self):
        self.client = Groq(
            api_key=settings.groq_api_key,
            timeout=30.0,
            max_retries=0
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str
    ) -> LLMResponse:

        response = self.client.chat.completions.create(
            model=settings.groq_model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_completion_tokens=1000
        )

        usage = response.usage

        return LLMResponse(
            answer=response.choices[0].message.content or "",
            provider="groq",
            model=response.model,
            usage=TokenUsage(
                prompt_tokens=usage.prompt_tokens,
                completion_tokens=usage.completion_tokens,
                total_tokens=usage.total_tokens
            )
        )