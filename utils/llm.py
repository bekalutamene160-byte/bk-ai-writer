import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL ="meta-llama/llama-3-8b-instruct"


def call_llm(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=1200,
            extra_headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "BK AI Writer"
            }
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"LLM ERROR: {str(e)}"