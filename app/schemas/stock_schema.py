from pydantic import BaseModel, Field,ConfigDict
from typing import Literal


class StockAnalysisRequest(BaseModel):
    symbol: str = Field(
        min_length=1,
        max_length=15,
        description="Stock ticker symbol"
    )

    analysis_type: Literal[
        "basic",
        "fundamental",
        "technical",
        "complete"
    ] = "basic"


class StockAnalysisResponse(BaseModel):
    symbol: str
    company_name: str
    exchange: str
    analysis_type: str
    status: str

class StockResearchReport(BaseModel):

    model_config = ConfigDict(extra="forbid")

    company_name: str
    symbol: str
    business_overview: str
    strengths: list[str]
    risks: list[str]
    growth_opportunities: list[str]