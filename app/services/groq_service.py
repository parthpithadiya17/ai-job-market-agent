from groq import Groq
from app.core.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)

def test_groq():
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = [
            {
                "role" : "user",
                "content" : "Say hello"
            }
        ]
    )
    return response.choices[0].message.content

print(test_groq())