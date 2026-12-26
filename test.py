from groq import Groq
from app.core.config import settings

client = Groq(
    api_key=settings.groq_api_key
)

response = client.chat.completions.create(
    model=settings.groq_model,
    messages=[
        {
            "role": "user",
            "content": "Explain TCS in simple terms."
        }
    ]
)

print(response.choices[0].message.content)