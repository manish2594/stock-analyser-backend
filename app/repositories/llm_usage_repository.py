from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.llm_usage_model import LLMUsage


def save_llm_usage(
    db: Session,
    symbol: str,
    provider: str,
    model: str,
    prompt_tokens: int,
    completion_tokens: int,
    total_tokens: int,
    input_cost_usd: Decimal,
    output_cost_usd: Decimal,
    total_cost_usd: Decimal
):

    usage = LLMUsage(
        symbol=symbol,
        provider=provider,
        model=model,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=total_tokens,
        input_cost_usd=input_cost_usd,
        output_cost_usd=output_cost_usd,
        total_cost_usd=total_cost_usd
    )

    try:
        db.add(usage)
        db.commit()
        db.refresh(usage)

        return usage

    except Exception:
        db.rollback()
        raise