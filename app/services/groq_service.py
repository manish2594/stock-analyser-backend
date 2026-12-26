import json
from groq import Groq
from app.core.config import settings
from app.schemas.stock_schema import StockResearchReport

client = Groq(
    api_key=settings.groq_api_key
)

SYSTEM_PROMPT = """
You are a professional equity research assistant.

Your responsibilities:
1. Explain company business models.
2. Identify business strengths and weaknesses.
3. Explain risks and growth opportunities.

Rules:
- Never invent financial figures.
- Never claim to have live market data unless supplied.
- Mention when information is unavailable.
- Do not guarantee stock returns.
"""


def build_stock_research_prompt(
    symbol: str,
    company_name: str,
    analysis_type: str
):
    prompt = f"""
    Analyse the following company.

    Stock Symbol: {symbol}
    Company Name: {company_name}
    Analysis Type: {analysis_type}

    Include:
    1. Business overview
    2. Revenue sources
    3. Competitive advantages
    4. Major business risks
    5. Future growth opportunities

    Clearly identify unavailable information.
    Do not invent financial figures.
    """
    return prompt


def generate_ai_response(prompt: str):

    response = client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=1000,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "stock_research_report",
                "strict": True,
                "schema": StockResearchReport.model_json_schema()
            }
        }
    )
    response_content = response.choices[0].message.content
    print("response content",response_content)
    result = StockResearchReport.model_validate_json(
        response_content
    )
   
    return result
