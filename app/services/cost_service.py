from decimal import Decimal

from app.core.config import settings
from app.core.constants import TOKENS_PER_MILLION


def calculate_llm_cost(
    prompt_tokens: int,
    completion_tokens: int
) -> dict:

    input_price = Decimal(
        str(settings.llm_input_price_per_million)
    )

    output_price = Decimal(
        str(settings.llm_output_price_per_million)
    )

    million = Decimal(TOKENS_PER_MILLION)

    input_cost = (
        Decimal(prompt_tokens) * input_price / million
    )

    output_cost = (
        Decimal(completion_tokens) * output_price / million
    )

    total_cost = input_cost + output_cost

    return {
        "input_cost_usd": float(input_cost),
        "output_cost_usd": float(output_cost),
        "total_cost_usd": float(total_cost)
    }