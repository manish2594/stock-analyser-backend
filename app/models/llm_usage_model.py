from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Integer,
    String,
    Numeric,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class LLMUsage(Base):

    __tablename__ = "llm_usage"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    symbol: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        index=True
    )

    provider: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    model: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    prompt_tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    completion_tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    total_tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    input_cost_usd: Mapped[Decimal] = mapped_column(
        Numeric(18, 10),
        nullable=False
    )

    output_cost_usd: Mapped[Decimal] = mapped_column(
        Numeric(18, 10),
        nullable=False
    )

    total_cost_usd: Mapped[Decimal] = mapped_column(
        Numeric(18, 10),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )