from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from app.core.config import settings

llm = ChatGroq(
            model=settings.groq_model,
            api_key=settings.groq_api_key,
            temperature=settings.llm_temperature,
            max_tokens=settings.llm_max_completion_tokens
            )

# Create reusable prompt template
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an experienced stock research assistant. "
        "Provide factual and balanced company research."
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
        """
    )
])

# Dynamic input
chain = prompt_template | llm
# Send prompt to Groq
response = chain.invoke({
    "company_name": "Tata Consultancy Services",
    "symbol": "TCS"
})

print(response.content)