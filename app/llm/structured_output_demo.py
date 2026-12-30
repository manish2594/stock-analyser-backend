
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from app.core.config import settings
from app.schemas.stock_schema import StockResearchReport
import json


# 1. Initialize Groq
llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=settings.llm_temperature,
    max_tokens=settings.llm_max_completion_tokens
)


# 2. Configure structured output
structured_llm = llm.with_structured_output(
    StockResearchReport
)


# 3. Create prompt
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an AI stock research assistant.

        Provide factual and balanced company research.
        Do not invent financial information.
        """
    ),
    (
        "human",
        """
        Research this company:

        Company: {company_name}
        Symbol: {symbol}

        Explain its business overview, strengths,
        risks and growth opportunities.
        """
    )
])


# 4. Create LCEL chain
chain = prompt_template | structured_llm


# 5. Execute
result = chain.invoke({
    "company_name": "Tata Consultancy Services",
    "symbol": "TCS"
})


# 6. Access Pydantic object
print("Company:", result.company_name)
print("Symbol:", result.symbol)
print("Overview:", result.business_overview)
print("Strengths:", result.strengths)
print("Risks:", result.risks)

# Convert to dictionary
print(result.model_dump())
print(json.dumps(result.model_dump(), indent=4, default=str))