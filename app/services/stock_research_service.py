from decimal import Decimal

from sqlalchemy.orm import Session

from app.llm.factory import get_llm_provider
from app.repositories.llm_usage_repository import save_llm_usage


SYSTEM_PROMPT = """
You are an AI stock research assistant.

Provide factual and balanced company research.
Do not invent financial information.
Mention when information is unavailable.
"""


def research_stock(
    db: Session,
    symbol: str,
    company_name: str
):

    prompt = f"""
    Research the company {company_name}.
    Stock symbol: {symbol}.

    Explain:
    1. Business overview
    2. Strengths
    3. Risks
    4. Growth opportunities
    """

    provider = get_llm_provider()

    result = provider.generate(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT
    )

    save_llm_usage(
        db=db,
        symbol=symbol,
        provider=result.provider,
        model=result.model,
        prompt_tokens=result.usage.prompt_tokens,
        completion_tokens=result.usage.completion_tokens,
        total_tokens=result.usage.total_tokens,
        input_cost_usd=Decimal(str(result.cost.input_cost_usd)),
        output_cost_usd=Decimal(str(result.cost.output_cost_usd)),
        total_cost_usd=Decimal(str(result.cost.total_cost_usd))
    )

    return result