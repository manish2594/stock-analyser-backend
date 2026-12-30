
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from app.core.config import settings
from app.llm.base import BaseLLMProvider
from app.llm.schemas import (
    LLMResponse,
    TokenUsage,
    CostDetails
)
from app.services.cost_service import calculate_llm_cost


class GroqProvider(BaseLLMProvider):

    def __init__(self):
        self.llm = ChatGroq(
            model=settings.groq_model,
            api_key=settings.groq_api_key,
            temperature=settings.llm_temperature,
            max_tokens=settings.llm_max_completion_tokens,
            timeout=settings.llm_timeout,
            max_retries=settings.llm_max_retries
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str
    ) -> LLMResponse:

        response = self.llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=prompt)
        ])

        # LangChain standard token usage
        usage = response.usage_metadata or {}

        # Fallback to provider-specific metadata
        if not usage:
            usage = response.response_metadata.get(
                "token_usage", {}
            )

        prompt_tokens = usage.get(
            "input_tokens",
            usage.get("prompt_tokens", 0)
        )

        completion_tokens = usage.get(
            "output_tokens",
            usage.get("completion_tokens", 0)
        )

        total_tokens = usage.get(
            "total_tokens",
            prompt_tokens + completion_tokens
        )

        cost = calculate_llm_cost(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens
        )

        return LLMResponse(
            answer=response.content,
            provider="groq",
            model=settings.groq_model,
            usage=TokenUsage(
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens
            ),
            cost=CostDetails(
                input_cost_usd=cost["input_cost_usd"],
                output_cost_usd=cost["output_cost_usd"],
                total_cost_usd=cost["total_cost_usd"]
            )
        )
