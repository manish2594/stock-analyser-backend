from app.llm.factory import get_llm_provider


SYSTEM_PROMPT = """
You are an AI stock research assistant.

Provide factual and balanced company research.
Do not invent financial information.
Mention when information is unavailable.
"""


def research_stock(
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

    return result