import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

_client = None


def get_client():
    global _client
    if _client is None:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY is not set. Add it to your .env file.")
        _client = genai.Client(api_key=api_key)
    return _client

def call_llm(system_prompt: str, user_prompt: str) -> str:
    prompt = f"""
{system_prompt}

User Input:
{user_prompt}
"""

    response = get_client().models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
