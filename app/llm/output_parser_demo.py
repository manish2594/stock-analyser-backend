
from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from app.core.config import settings
from app.schemas.stock_schema import StockResearchReport


# 1. Initialize Groq
llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=settings.llm_temperature,
    max_tokens=settings.llm_max_completion_tokens
)


# 2. Initialize Pydantic Output Parser
parser = PydanticOutputParser(
    pydantic_object=StockResearchReport
)


# 3. Create prompt template
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an AI stock research assistant.
        Provide factual and balanced company research.
        Do not invent financial information.
        Follow the requested output format exactly.
        """
    ),
    (
        "human",
        """
        Research the following company:

        Company Name: {company_name}
        Stock Symbol: {symbol}

        Explain:
        1. Business overview
        2. Strengths
        3. Risks
        4. Growth opportunities

        {format_instructions}
        """
    )
])


# 4. Create LCEL chain
chain = (
    prompt_template
    | llm
    | parser
)


# 5. Execute chain
result = chain.invoke({
    "company_name": "Tata Consultancy Services",
    "symbol": "TCS",
    "format_instructions": parser.get_format_instructions()
})


# 6. Access structured result
print("Company:", result.company_name)
print("Symbol:", result.symbol)
print("Overview:", result.business_overview)

print("Strengths:")
for strength in result.strengths:
    print("-", strength)

print("Risks:")
for risk in result.risks:
    print("-", risk)

print("Growth opportunities:")
for opportunity in result.growth_opportunities:
    print("-", opportunity)


# 7. Convert to dictionary if required
result_dict = result.model_dump()

print("Complete structured response:", result_dict)
